const CASES = [
{title:'Your First Case', theme:'#e4d9e9', rooms:['Living room','Main bedroom','Hall','Dining room'], map:['000111','000111','000111','222333','222333','222333'], objects:{window:[1,4],rug:[8],bed:[10,16],table:[18,23,30],plant:[26,29]}, people:[['Adam','In front of a window.','window'],['Bella','In the hall.','room:2'],['Cora','On the rug.','rug'],['David','On the bed.','bed'],['Ella','Next to a plant.','near:plant'],['Vincent','The victim.','victim']]},
{title:'Holiday Cottage',theme:'#dcecf0',rooms:['Main bedroom','Bathroom','Guest bedroom','Living room'],map:['001122','001122','001122','001122','333333','333333'],objects:{table:[2,33],tv:[4,30],chair:[6],plant:[11,24],bed:[12,13,16,17]},people:[['Arianna','Next to a TV.','near:tv'],['Brian','Sitting in an armchair.','chair'],['Colinda','In the bathroom.','room:1'],['Daan','Next to a plant and on a bed.','near:plant&bed'],['Eddy','Next to a bed.','near:bed'],['Vito','The victim.','victim']]},
{title:'Full English Breakfast',theme:'#dcd9ef',rooms:['Guest bedroom','Bathroom','Main bedroom','Kitchen','Living room'],map:['011133','011133','022233','022244','004444','004444'],objects:{bed:[0,6,19,20],rug:[12,18,21],table:[4,5,15],chair:[9,26],plant:[16,22],tv:[32],window:[23]},people:[['Alexander','Sitting on a bed.','bed'],['Bas','In the kitchen.','room:3'],['Clarissa','Next to a table.','near:table'],['Diana','Next to the TV.','near:tv'],['Elsa','In front of the window.','window'],['Vladimir','The victim.','victim']]},
{title:'Four Windows',theme:'#f4e9d5',rooms:['Living room','Main bedroom','Bathroom','Guest bedroom'],map:['000111','000111','000111','222333','222333','222333'],objects:{window:[0,5,30,35],chair:[6,11,29],tv:[7],table:[14,24,25,32],bed:[9,10],plant:[22,28]},people:[['Antonio','In a corner.','corner'],['Ben','Sitting in an armchair.','chair'],['Caro','In front of a window.','window'],['Dahlia','Not next to a wall.','interior'],['Emmy','Next to a plant.','near:plant'],['Valeria','The victim.','victim']]},
{title:'Study Group',theme:'#e4d9e9',rooms:['Living room','Study','Bathroom','Main bedroom'],map:['001133','001133','001133','002233','002233','002233'],objects:{chair:[0,8,13,27],window:[1,4,18],plant:[14,32],tv:[24],table:[17,26,35],bed:[22,23]},people:[['Aaron','On the bed.','bed'],['Bruno','The only person sitting in an armchair.','only:chair'],['Clara','The only person in front of a window.','only:window'],['Donna','In the bathroom.','room:2'],['Eveline','Next to the TV.','near:tv'],['Victor','The victim.','victim']]}
];

// Board coordinates are zero-based, row-major. The search does not use answer keys.
function engine(p){
 const n=p.map.length, size=n*n, room=s=>p.map[Math.floor(s/n)][s%n], r=s=>Math.floor(s/n), c=s=>s%n;
 const has=(type,s)=>(p.objects[type]||[]).includes(s);
 const blocked=s=>['table','tv','plant','bookcase','crate','till'].some(t=>has(t,s));
 const wall=(s,dr,dc)=>{const y=r(s)+dr,x=c(s)+dc;return y<0||x<0||y>=n||x>=n||room(s)!==room(y*n+x);};
 const near=(s,type)=>(p.objects[type]||[]).some(t=>Math.abs(r(s)-r(t))+Math.abs(c(s)-c(t))===1&&room(s)===room(t));
 function test(s,rule){return rule.split('&').every(k=>{if(k==='victim')return true;if(k==='corner')return (wall(s,1,0)||wall(s,-1,0))&&(wall(s,0,1)||wall(s,0,-1));if(k==='interior')return ![[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>wall(s,a,b));if(k.startsWith('room:'))return room(s)===k.slice(5);if(k.startsWith('near:'))return near(s,k.slice(5));if(k.startsWith('only:'))return has(k.slice(5),s);return has(k,s);});}
 const domains=p.people.map(person=>Array.from({length:size},(_,s)=>s).filter(s=>!blocked(s)&&test(s,person[2])));
 const exclusive=p.people.flatMap((a,i)=>a[2].split('&').filter(k=>k.startsWith('only:')).map(k=>[i,k.slice(5)]));
 function solve(fixed={},excluded=[],limit=10000){
  const d=domains.map((a,i)=>a.filter(s=>(fixed[i]==null||fixed[i]===s)&&!excluded.includes(s)&&exclusive.every(([j,t])=>i===j||!has(t,s))));
  const a=Array(p.people.length).fill(-1),results=[];let capped=false;
  function visit(rows,cols){if(results.length>=limit){capped=true;return;}let best=-1,opts;for(let i=0;i<a.length;i++)if(a[i]===-1){let available=d[i].filter(s=>!(rows&(1<<r(s)))&&!(cols&(1<<c(s))));if(!available.length)return;if(best<0||available.length<opts.length){best=i;opts=available;}}
   if(best===-1){const v=a[a.length-1],others=a.slice(0,-1).filter(s=>room(s)===room(v));if(others.length===1)results.push(a.slice());return;}
   for(const s of opts){a[best]=s;visit(rows|(1<<r(s)),cols|(1<<c(s)));a[best]=-1;if(capped)return;}
  }visit(0,0);return {results,capped};
 }
 return {n,room,r,c,has,blocked,near,domains,solve};
}

