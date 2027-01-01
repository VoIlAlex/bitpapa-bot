import React from "react";
import "./index.scss";
import Header from "../../sections/Header";
import LoginForm from "../../sections/LoginForm";
import {usePageTitle} from "../../../hooks/usePageTitle";
import Footer from "../../sections/Footer";


export default () => {
    usePageTitle("Login");
    return (
        <div className="login-page">
            <Header />
            <LoginForm className="login-page__form" />
            <Footer />
        </div>
    )
}
