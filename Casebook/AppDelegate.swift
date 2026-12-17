import UIKit
import WebKit

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {
    var window: UIWindow?
    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]? = nil) -> Bool {
        let w = UIWindow(frame: UIScreen.main.bounds)
        w.rootViewController = CasebookViewController()
        w.makeKeyAndVisible()
        window = w
        return true
    }
}

// A weak forwarding handler avoids a WKWebView/controller retain cycle.
final class StorageProxy: NSObject, WKScriptMessageHandler {
    weak var owner: CasebookViewController?
    init(_ owner: CasebookViewController) { self.owner = owner }
    func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
        owner?.receiveStorage(message)
    }
}

final class CasebookViewController: UIViewController, WKNavigationDelegate, WKUIDelegate {
    private let defaultsKey = "Casebook.NativeProgress.v1"
    private var web: WKWebView!
    private var webRoot: URL!
    private var storage: [String: String] {
        get { UserDefaults.standard.dictionary(forKey: defaultsKey) as? [String: String] ?? [:] }
        set { UserDefaults.standard.set(newValue, forKey: defaultsKey) }
    }
    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = UIColor(red: 0.94, green: 0.93, blue: 0.96, alpha: 1)
        guard let root = Bundle.main.url(forResource: "Web", withExtension: nil) else {
            showError("The bundled Casebook files are missing. Rebuild the app using prepare-web.sh.")
            return
        }
        webRoot = root
        let configuration = WKWebViewConfiguration()
        configuration.websiteDataStore = .default()
        configuration.userContentController.add(StorageProxy(self), name: "casebookStorage")
        // The pages already use localStorage. A native mirror persists it consistently across
        // file URLs and app updates, rather than depending on browser cache or file origins.
        installStorageScript(on: configuration.userContentController)
        web = WKWebView(frame: .zero, configuration: configuration)
        web.navigationDelegate = self
        web.uiDelegate = self
        web.isOpaque = false
        web.backgroundColor = view.backgroundColor
        web.scrollView.backgroundColor = view.backgroundColor
        web.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(web)
        NSLayoutConstraint.activate([
            web.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor),
            web.bottomAnchor.constraint(equalTo: view.safeAreaLayoutGuide.bottomAnchor),
            web.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            web.trailingAnchor.constraint(equalTo: view.trailingAnchor)
        ])
        openLibrary()
    }
    private func installStorageScript(on controller: WKUserContentController) {
        controller.removeAllUserScripts()
        let data = (try? JSONSerialization.data(withJSONObject: storage, options: [.sortedKeys, .fragmentsAllowed])) ?? Data("{}".utf8)
        let seed = String(decoding: data, as: UTF8.self)
        let js = """
        (function(){
          const values = Object.assign(Object.create(null), \(seed));
          const send = (m) => { try { window.webkit.messageHandlers.casebookStorage.postMessage(m) } catch (_) {} };
          const shim = {
            get length(){ return Object.keys(values).length },
            key(i){ return Object.keys(values)[i] ?? null },
            getItem(k){ k=String(k); return Object.prototype.hasOwnProperty.call(values,k)?values[k]:null },
            setItem(k,v){ k=String(k); v=String(v); values[k]=v; send({op:'set',key:k,value:v}) },
            removeItem(k){ k=String(k); delete values[k]; send({op:'remove',key:k}) },
            clear(){ for(const k of Object.keys(values)){delete values[k]} send({op:'clear'}) }
          };
          try { Object.defineProperty(window,'localStorage',{configurable:true,get:()=>shim}); } catch (_) {}
        })();
        """
        controller.addUserScript(WKUserScript(source: js, injectionTime: .atDocumentStart, forMainFrameOnly: true))
    }
    func receiveStorage(_ message: WKScriptMessage) {
        guard message.frameInfo.isMainFrame, let item = message.body as? [String: Any], let op = item["op"] as? String else { return }
        var data = storage
        if op == "clear" { data.removeAll() }
        else if let key = item["key"] as? String, key.hasPrefix("casebook") {
            if op == "set", let value = item["value"] as? String { data[key] = value }
            if op == "remove" { data.removeValue(forKey: key) }
        }
        storage = data
        // Each subsequent document receives the latest state, including after app termination.
        installStorageScript(on: web.configuration.userContentController)
    }
    private func openLibrary() {
        guard let root = webRoot else { return }
        web.loadFileURL(root.appendingPathComponent("index.html"), allowingReadAccessTo: root)
    }
    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        guard let url = action.request.url else { decisionHandler(.cancel); return }
        // Allow bundled files only. All gameplay is deliberately offline.
        if url.isFileURL, url.standardizedFileURL.path.hasPrefix(webRoot.standardizedFileURL.path + "/") { decisionHandler(.allow) }
        else if url.scheme == "about" || url.scheme == "blob" || url.scheme == "data" { decisionHandler(.allow) }
        else { decisionHandler(.cancel) }
    }
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        installStorageScript(on: webView.configuration.userContentController)
        if let url = webView.url, url.isFileURL { webView.loadFileURL(url, allowingReadAccessTo: webRoot) }
        else { openLibrary() }
    }
    func webView(_ webView: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!, withError error: Error) {
        if (error as NSError).code == NSURLErrorCancelled { return }
        showError("Casebook could not open the local page. " + error.localizedDescription)
    }
    private func showError(_ message: String) {
        let label = UILabel()
        label.numberOfLines = 0; label.textAlignment = .center; label.text = message
        label.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(label)
        NSLayoutConstraint.activate([label.centerYAnchor.constraint(equalTo: view.centerYAnchor),
            label.leadingAnchor.constraint(equalTo: view.leadingAnchor, constant: 24),
            label.trailingAnchor.constraint(equalTo: view.trailingAnchor, constant: -24)])
    }
    func webView(_ webView: WKWebView, runJavaScriptAlertPanelWithMessage message: String, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping () -> Void) {
        let alert = UIAlertController(title: "Casebook", message: message, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler() })
        present(alert, animated: true)
    }
    func webView(_ webView: WKWebView, runJavaScriptConfirmPanelWithMessage message: String, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping (Bool) -> Void) {
        let alert = UIAlertController(title: "Casebook", message: message, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: "Cancel", style: .cancel) { _ in completionHandler(false) })
        alert.addAction(UIAlertAction(title: "Continue", style: .default) { _ in completionHandler(true) })
        present(alert, animated: true)
    }
}
