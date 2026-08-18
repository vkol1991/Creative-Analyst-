import React from 'react'
import { createRoot } from 'react-dom/client'

function App(){
  const [items, setItems] = React.useState([])

  React.useEffect(()=>{
    fetch('/creatives').then(r=>r.json()).then(setItems).catch(()=>{})
  },[])

  return (
    React.createElement('div', {style: {padding: 20}}, 
      React.createElement('h1', null, 'Creative Analyst - Gallery (MVP)'),
      items.length === 0 ? React.createElement('p', null, 'No creatives yet — run ingestion or connect scraper.') : null,
      React.createElement('div', {style: {display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 12}},
        items.map(it => React.createElement('div', {key: it.id, style: {border: '1px solid #ddd', padding: 8}},
          React.createElement('div', null, React.createElement('strong', null, it.source)),
          React.createElement('div', null, it.media_type),
          React.createElement('div', null, it.captured_at)
        ))
      )
    )
  )
}

createRoot(document.getElementById('root')).render(React.createElement(App))
