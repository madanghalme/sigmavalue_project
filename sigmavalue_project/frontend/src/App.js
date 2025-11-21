import React, {useState} from 'react';
import { Line } from 'react-chartjs-2';
export default function App(){
  const [query, setQuery] = useState('');
  const [summary, setSummary] = useState('');
  const [chart, setChart] = useState(null);
  const [table, setTable] = useState([]);
  async function analyze(e){
    e && e.preventDefault();
    const form = new FormData();
    form.append('query', query);
    const res = await fetch('/api/analyze/', {method:'POST', body: form});
    const j = await res.json();
    setSummary(j.summary || '');
    setChart(j.chart || null);
    setTable(j.table || []);
  }
  return (<div style={{padding:20, fontFamily:'Arial'}}>
    <h2>Mini Real Estate Chatbot</h2>
    <form onSubmit={analyze}>
      <input placeholder="e.g., Wakad or Compare A and B" value={query} onChange={e=>setQuery(e.target.value)} style={{width:400}} />
      <button type="submit">Analyze</button>
    </form>
    <div style={{marginTop:20}}>
      <h3>Summary</h3>
      <div>{summary}</div>
    </div>
    <div style={{marginTop:20}}>
      <h3>Chart</h3>
      {chart && chart.labels && <Line data={{labels: chart.labels, datasets: [{label: chart.datasets[0].label, data: chart.datasets[0].data}]}} />}
    </div>
    <div style={{marginTop:20}}>
      <h3>Filtered Table</h3>
      <table border="1" cellPadding="6">
        <thead>
          <tr>{table[0] && Object.keys(table[0]).map(k=><th key={k}>{k}</th>)}</tr>
        </thead>
        <tbody>
          {table.map((row,i)=><tr key={i}>{Object.values(row).map((v,ii)=><td key={ii}>{v}</td>)}</tr>)}
        </tbody>
      </table>
    </div>
  </div>);
}
