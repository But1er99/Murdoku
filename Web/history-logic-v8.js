(function(root){
 const data=root.HISTORY_LOGIC;
 const allowed='.chdmu';
 function create(n,people){
  const d=data[n];if(!d)return null;
  const {rows:R,cols:C}=d, ks=people.map((_,j)=>j===people.length-1?'V':String.fromCharCode(65+j));
  const clue=k=>d.clues[k]||{}, role=k=>people[ks.indexOf(k)]?.name.match(/\[(Noble|Commoner|Knight)\]/)?.[1];
  const r=q=>Math.floor(q/C), c=q=>q%C, valid=q=>q>=0&&q<R*C&&d.rooms[q]!=='.';
  const room=q=>d.rooms[q], obj=q=>d.objects[q], blocked=q=>!valid(q)||!allowed.includes(obj(q));
  const adj=q=>[[r(q)-1,c(q)],[r(q)+1,c(q)],[r(q),c(q)-1],[r(q),c(q)+1]].filter(([a,b])=>a>=0&&a<R&&b>=0&&b<C).map(([a,b])=>a*C+b);
  const wall=(q,dr,dc)=>{let a=r(q)+dr,b=c(q)+dc;return a<0||a>=R||b<0||b>=C||room(a*C+b)!==room(q)};
  const corner=q=>(wall(q,-1,0)||wall(q,1,0))&&(wall(q,0,-1)||wall(q,0,1));
  const related=(op,q,t)=>({south:r(q)>r(t),north:r(q)<r(t),east:c(q)>c(t),west:c(q)<c(t),east1:c(q)===c(t)+1,sameRoom:room(q)===room(t)})[op];
  function unary(k,q){if(blocked(q))return false;let f=clue(k),z=role(k),noble=d.nobles.includes(room(q));if(z==='Noble'&&!noble||z==='Commoner'&&noble)return false;
   if(f.room&&f.room!==room(q)||f.on&&!f.on.includes(obj(q))||f.row!=null&&r(q)!==f.row||f.col!=null&&c(q)!==f.col||f.corner&&!corner(q)||f.door&&!d.doors?.includes(q)||f.noDoor&&d.doors?.includes(q))return false;
   if(f.next&&!adj(q).some(t=>room(t)===room(q)&&f.next.includes(obj(t))))return false;
   for(let j of ks)if(j!==k&&clue(j).only?.includes(obj(q)))return false;
   return true;
  }
  const domains=Object.fromEntries(ks.map(k=>[k,Array.from({length:R*C},(_,q)=>q).filter(q=>unary(k,q))]));
  function pair(k,q,j,t){if(r(q)===r(t)||c(q)===c(t))return false;for(let [op,x] of clue(k).rel||[])if(x===j&&!related(op,q,t))return false;for(let [op,x] of clue(j).rel||[])if(x===k&&!related(op,t,q))return false;
   for(let [a,b,u,v] of [[k,j,q,t],[j,k,t,q]]){let e=clue(a).eitherOn;if(e&&e[0]===b&&obj(u)!==e[1]&&obj(v)!==e[1])return false;}
   return true;
  }
  function consistent(a){if(a.V!=null&&Object.entries(a).filter(([k,q])=>k!=='V'&&room(q)===room(a.V)).length>1)return false;
   for(let k of Object.keys(a)){if(!unary(k,a[k]))return false;for(let j of Object.keys(a))if(j!==k&&!pair(k,a[k],j,a[j]))return false;}
   if(Object.keys(a).length===ks.length){if(ks.filter(k=>k!=='V'&&room(a[k])===room(a.V)).length!==1)return false;for(let k of ks)if(clue(k).notAlone&&!ks.some(j=>j!==k&&room(a[j])===room(a[k])))return false;}
   return true;
  }
  // Show local clue candidates, not deductions about unplaced suspects.
  // This matches Volume 1: the selected person's own domain and the
  // constraints from already placed people, manual crosses and void cells.
  function candidates(k,fixed={},marks=[],voids=[]){
   const reject=new Set([...marks,...voids]);
   return (domains[k]||[]).filter(q=>!reject.has(q)&&
    Object.entries(fixed).every(([j,t])=>j===k||pair(k,q,j,t)));
  }
  function solve(fixed={},marks=[],voids=[],limit=2){const out=[],reject=new Set([...marks,...voids]);function rec(a){if(out.length>=limit||!consistent(a))return;if(Object.keys(a).length===ks.length){out.push({...a});return;}let choices=ks.filter(k=>!(k in a)).map(k=>[k,domains[k].filter(q=>!reject.has(q)&&consistent({...a,[k]:q}))]).sort((x,y)=>x[1].length-y[1].length);let [k,qs]=choices[0];for(let q of qs){rec({...a,[k]:q});if(out.length>=limit)break;}}rec({...fixed});return out;}
  return {d,valid,blocked,candidates,solve,consistent,domains};
 }
 root.makeHistoricalLogic=create;
})(typeof window==='undefined'?globalThis:window);
