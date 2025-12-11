import { initializeApp } from "firebase/app";
import { getFirestore } from 'firebase/firestore';

const firebaseConfig = {
  apiKey: "AIzaSyDTzN3Fw-8GStKKUvHT_XHfV1jjc01dstY",
  authDomain: "error-usability.firebaseapp.com",
  projectId: "error-usability",
  storageBucket: "error-usability.firebasestorage.app",
  messagingSenderId: "47022593828",
  appId: "1:47022593828:web:2045476ce0e618ad1385b1"
};

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);

export { db };