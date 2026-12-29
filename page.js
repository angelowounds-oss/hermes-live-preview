'use strict'
const el = id => document.getElementById(id)
const preference = new URL(location.href).searchParams.get('lang')
const ko = preference === 'ko' || (preference !== 'en' && /^ko/i.test(navigator.language))
document.documentElement.lang = ko ? 'ko' : 'en'
if (!ko) {
  document.title = 'Live Preview · Install in Hermes Desktop'
  el('lang').textContent = '한국어'
  el('lang').href = '?lang=ko'
  el('lang').hreflang = 'ko'
  el('guide').href = 'guide.html#en'
}
function show(compare) {
  el('shot').src = compare ? 'compare.png' : 'demo.png'
  el('shot').alt = compare ? (ko ? '이전 화면과 최근 저장본의 비교' : 'Previous and current preview shown together') : (ko ? '산과 호수 예제를 실행한 프리뷰 패널' : 'Live Preview showing the Alpine light demo')
  el('demo').setAttribute('aria-pressed',String(!compare))
  el('compare').setAttribute('aria-pressed',String(compare))
}
show(false)
el('demo').addEventListener('click',()=>show(false))
el('compare').addEventListener('click',()=>show(true))
el('install').addEventListener('click',()=>{ el('help').open = true })

