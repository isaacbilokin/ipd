(function(){
var m=new Date().getMonth(),n=document.querySelectorAll('[data-month]');n.forEach(function(d){d.hidden=+d.dataset.month!==m});
var ms=document.querySelectorAll('.month');if(ms[m])ms[m].classList.add('is-now');
// On phones, start the map on the house rather than the empty left edge
var w=document.querySelector('.mapwrap');if(w&&w.scrollWidth>w.clientWidth)w.scrollLeft=(w.scrollWidth-w.clientWidth)*.48;
function v(id){var x=parseFloat(document.getElementById(id).value);return isFinite(x)&&x>0?x:0}
function f(x){return Math.round(x).toLocaleString('en-AU')}
function round(x){var s=x>=10000?1000:100;return Math.round(x/s)*s}
var days=[31,28,31,30,31,30,31,31,30,31,30,31],names='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
// Month by month balance, run for several average years so the start level stops mattering
function run(size,inn,use){var level=size,low=size,short=0,end=[];for(var y=0;y<6;y++)for(var i=0;i<12;i++){level=Math.min(size,level+inn[i]);level-=use[i];var s=0;if(level<0){s=-level;level=0}if(y===5){end[i]=level;short+=s;low=Math.min(low,level)}}return{end:end,low:low,short:short}}
var calc={
tank:function(o,form){
 var rain=names.map(function(_,i){return v('t-m'+i)}),daily=v('t-people')*v('t-use'),k=v('t-roof')*Math.min(v('t-eff'),100)/100,size=v('t-size');
 var inn=rain.map(function(r){return r*k}),use=days.map(function(d){return d*daily}),a=inn.reduce(function(x,y){return x+y},0),b=daily*365,r=run(size,inn,use),h='';
 if(!daily||!k||!size){o.innerHTML='<p>Fill in the roof, people, water use and tank size to see an answer.</p>';return}
 if(a<b)h='<p class="r bad">Your roof can\'t catch enough for a year.</p><p>You\'d be about '+f(round(b-a))+' litres short, whatever the tank size. Add roof, use less, or plan on carting water.</p>';
 else if(r.short>0){var s=size;while(run(s,inn,use).short>0&&s<2e6)s+=1000;h='<p class="r bad">That tank runs dry in an average year.</p><p>About '+f(s)+' litres would get you through, with nothing spare for drought or fire.</p>'}
 else h='<p class="r">That tank lasts through an average year.</p><p>At its lowest it holds about '+f(round(r.low))+' litres. A drier year will take it lower.</p>';
 h+='<p>Caught in a year: <strong>'+f(round(a))+' litres</strong>. Used in a year: <strong>'+f(round(b))+' litres</strong>. A full tank lasts <strong>'+f(size/daily)+' days</strong> without rain.</p><p>Tank level at the end of each month:</p>';
 o.innerHTML=h;form.querySelector('.chart').innerHTML=r.end.map(function(e,i){var p=e/size*100;return '<div'+(p<20?' class="low"':'')+'><b style="--h:'+Math.max(p,2).toFixed(0)+'"></b>'+names[i].charAt(0)+'</div>'}).join('')},
power:function(o){var k=v('p-w')/1000*v('p-h')*v('p-d'),c=k*v('p-c')/100;o.innerHTML='<p class="r">About $'+f(c)+' a year</p><p>'+f(k)+' kWh a year, or $'+(c/52).toFixed(2)+' a week averaged over the year.</p>'},
stock:function(o){var cap=v('s-ha')*v('s-cap'),u=v('s-wether')+v('s-ewe')*2.5+v('s-weaner')*6+v('s-cow')*10,d=cap-u,n=function(x){return +x.toFixed(1)};
 o.innerHTML=(d>=0?'<p class="r">That fits, with '+n(d)+' DSE to spare.</p>':'<p class="r bad">Too many, by '+n(-d)+' DSE.</p>')+'<p>Your land carries about <strong>'+n(cap)+' DSE</strong> and these animals need <strong>'+n(u)+' DSE</strong>. '+(d<0?'You\'d be buying in feed or losing the grass.':'Keep the spare for a dry season.')+'</p>'}
};
document.querySelectorAll('.calc').forEach(function(form){var o=form.querySelector('.out'),go=function(){calc[form.dataset.calc](o,form)};
 form.addEventListener('submit',function(e){e.preventDefault()});
 var town=form.querySelector('#t-town'),pre=form.querySelector('#p-pre');
 function fill(){town.value.split(',').forEach(function(x,i){document.getElementById('t-m'+i).value=x})}
 if(town){fill();town.addEventListener('change',function(){fill();go()})}
 if(pre)pre.addEventListener('change',function(){var p=pre.value.split(',');['p-w','p-h','p-d'].forEach(function(id,i){document.getElementById(id).value=p[i]});go()});
 form.addEventListener('input',go);go()});
})();
