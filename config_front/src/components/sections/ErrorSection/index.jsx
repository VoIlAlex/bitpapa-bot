import React, {useEffect} from "react";
import "./index.scss";
import {useAtomValue} from "jotai";
import {errorAtom} from "../../../atoms";


export default () => {
    const error = useAtomValue(errorAtom);
    useEffect(() => {
        console.log(error)
    }, [error])
    return error ? (
        <div className="error-section">
            <h1 className="error-section__header">Error occurred during initialization.</h1>
            <p className="error-section__text">{error}</p>
        </div>
    ) : null
}
