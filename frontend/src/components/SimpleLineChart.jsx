import React from "react";
import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, Tooltip } from "recharts";

export default function SimpleLineChart({ data }){
  // expect data: [{ds: 'YYYY-MM-DD', yhat: number, yhat_lower: number, yhat_upper: number}, ...]
  if(!data) return null;
  const formatted = data.map(row => ({ ds: row.ds, y: Math.round(row.yhat*100)/100 }));
  return (
    <div style={{width:'100%', height:300}}>
      <ResponsiveContainer>
        <LineChart data={formatted}>
          <XAxis dataKey="ds" />
          <YAxis />
          <Tooltip />
          <Line type="monotone" dataKey="y" stroke="#8884d8" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

