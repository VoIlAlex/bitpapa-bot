import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import {RouterProvider} from "react-router-dom";
import {router} from "./components/infrastructure/AppRouter";
import {RecoilRoot} from "recoil";
import UserProvider from "./components/hoc/UserProvider";

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
      <RecoilRoot>
          <UserProvider>
              <RouterProvider router={router}/>
          </UserProvider>
      </RecoilRoot>
  </React.StrictMode>
);
