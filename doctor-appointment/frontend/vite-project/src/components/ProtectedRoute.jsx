import React from "react";
import { Navigate } from "react-router-dom";//“Send the user to another route immediately.”
import { useSelector } from "react-redux";
//useSelector is used to read data from the Redux store inside a React component.
const ProtectedRoute=({children,role})=>{
    const user=useSelector((state)=>state.auth.user);
    if(!user)return <Navigate to="/login"/>

if(role && user.role!=role)return <Navigate to="/"/>
return children;
};
export default ProtectedRoute;
