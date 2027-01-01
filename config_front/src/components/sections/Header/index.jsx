import React from "react";
import "./index.scss";
import {useAtomValue} from "jotai";
import {userAtom} from "../../../atoms";

export default () => {
    const currentUser = useAtomValue(userAtom);

    const logout = () => {
        localStorage.removeItem("access_token");
        localStorage.removeItem("refresh_token");
        window.location.href = "/login";
    }

    return (
        <div className="header">
            {currentUser ? (
                <>
                    <a className="header__home" href="/">bitpapa bot</a>
                    <button className="header__logout" onClick={logout}>Logout</button>
                </>
            ) : null}
        </div>
    )
}
