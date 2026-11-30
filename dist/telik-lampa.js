/* TELIK Lampa Hub: standalone, opt-in and fail-safe. Generated modules appear after this shell. */
(function (root) {
  'use strict';
  if (root.TelikLampaHub && root.TelikLampaHub.initialized) return;
  var hub = {initialized:true, modules:{}, errors:[], register:function(id, fn) {
    if (!/^[a-z0-9_-]+$/.test(id) || this.modules[id]) return;
    this.modules[id] = fn;
  }};
  root.TelikLampaHub = hub;
  var defaults = { online:false, radio:false, tv:false };
  function ready() {
    var L = root.Lampa;
    if (!L || !L.SettingsApi || !L.Storage) return false;
    try {
      var component='telik_quick_start';
      L.SettingsApi.addComponent({component:component,name:'ТЕЛИК — Быстрый старт',icon:'settings'});
      function toggle(name, title, initial) {
        var key='telik_hub_'+name;
        L.SettingsApi.addParam({component:component,param:{name:key,type:'trigger',default:initial},field:{name:title},onChange:function(){
          hub.modules['setting_'+name] = !!L.Storage.field(key);
        }});
      }
      toggle('online','Фильмы и сериалы (в разработке)',defaults.online);
      toggle('radio','Радио (в разработке)',defaults.radio);
      toggle('tv','ТВ-плейлисты (в разработке)',defaults.tv);
      L.SettingsApi.addParam({component:component,param:{name:'telik_hub_reset',type:'button'},field:{name:'Сбросить пресет ТЕЛИК'},onChange:function(){
        Object.keys(defaults).forEach(function(k){L.Storage.set('telik_hub_'+k,defaults[k]);});
        if (L.Noty && L.Noty.show) L.Noty.show('Настройки ТЕЛИК сброшены. Перезапустите Lampa.');
      }});
    } catch (e) { hub.errors.push('settings:'+String(e)); return false; }
    return true;
  }
  hub.ready = ready;
  if (!ready()) {
    var attempts=0;
    var timer=root.setInterval(function(){if(ready() || ++attempts>=40)root.clearInterval(timer);},250);
  }
})(window);

/* module core */
try{
(function (Lampa, hub) {
  'use strict';
  hub.register('core', function () { return true; });
})(window.Lampa, window.TelikLampaHub);

}catch(e){window.TelikLampaHub.errors.push("core"+":"+String(e));}
