import React, { useState, useEffect } from "react";

function App() {
  const [user, setUser] = useState(null);
  const [form, setForm] = useState({});
  const [appointments, setAppointments] = useState([]);

  const API = "https://appointment-app-3-4chk.onrender.com";

  const register = () => {
    fetch(`${API}/register`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify(form)
    }).then(()=>alert("Registered"));
  };

  const login = () => {
    fetch(`${API}/login`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify(form)
    })
    .then(res=>res.json())
    .then(setUser);
  };

  const fetchAppointments = () => {
    fetch(`${API}/appointments/${user.id}`)
      .then(res=>res.json())
      .then(setAppointments);
  };

  const book = () => {
    fetch(`${API}/appointments`, {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body: JSON.stringify({
        user_id:user.id,
        date:form.date,
        time:form.time
      })
    }).then(fetchAppointments);
  };

  useEffect(()=>{
    if(user) fetchAppointments();
  },[user]);

  return (
    <div className="container mt-4">
      <h2 className="text-center">Appointment Booking</h2>

      {!user ? (
        <div className="card p-3">
          <input className="form-control mb-2" placeholder="Name"
            onChange={e=>setForm({...form,name:e.target.value})}/>
          <input className="form-control mb-2" placeholder="Email"
            onChange={e=>setForm({...form,email:e.target.value})}/>
          <input className="form-control mb-2" placeholder="Password"
            onChange={e=>setForm({...form,password:e.target.value})}/>

          <button className="btn btn-success mb-2" onClick={register}>Register</button>
          <button className="btn btn-primary" onClick={login}>Login</button>
        </div>
      ) : (
        <>
          <h4>Welcome {user.name}</h4>

          <div className="card p-3 mb-3">
            <input type="date" className="form-control mb-2"
              onChange={e=>setForm({...form,date:e.target.value})}/>
            <input className="form-control mb-2" placeholder="Time"
              onChange={e=>setForm({...form,time:e.target.value})}/>
            <button className="btn btn-warning" onClick={book}>Book</button>
          </div>

          <ul className="list-group">
            {appointments.map(a=>(
              <li className="list-group-item d-flex justify-content-between">
                {a.date} - {a.time}
                <button className="btn btn-danger btn-sm"
                  onClick={()=>{
                    fetch(`${API}/appointments/${a.id}`,{method:"DELETE"})
                      .then(fetchAppointments);
                  }}>Cancel</button>
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
}

export default App;