import React from "react";
import "./index.scss";
import {useParams} from "react-router";
import Header from "../../sections/Header";
import OfferForm from "../../sections/OfferForm";
import {usePageTitle} from "../../../hooks/usePageTitle";
import Footer from "../../sections/Footer";
import ErrorSection from "../../sections/ErrorSection";

export default () => {
    const { offerId } = useParams();
    usePageTitle(offerId === "new" ? "New offer" : `Offer #${offerId}`);

    return (
        <div className="offer-page">
            <Header />
            <ErrorSection />
            <div className="offer-page__form-container">
                <OfferForm className="offer-page__form" offerId={offerId}/>
            </div>
            <Footer />
        </div>
    )
}