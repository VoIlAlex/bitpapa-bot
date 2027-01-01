import React from "react";
import "./index.scss";
import Header from "../../sections/Header";
import OffersList from "../../sections/OffersList";
import {usePageTitle} from "../../../hooks/usePageTitle";
import Footer from "../../sections/Footer";


export default () => {
    usePageTitle("Home");
    return (
        <div className="home-page">
            <Header />
            <OffersList className="home-page__offers-list" />
            <Footer />
        </div>
    )
}
