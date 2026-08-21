import axios from "axios";


const API = axios.create({

  baseURL:
    "http://127.0.0.1:8000",

  timeout: 120000

});


export async function analyzeStatement(
  file
) {

  const formData =
    new FormData();


  formData.append(
    "file",
    file
  );


  const response =
    await API.post(
      "/analysis/",
      formData,
      {
        headers: {
          "Content-Type":
            "multipart/form-data"
        }
      }
    );


  return response.data;
}


export async function uploadFile(
  file
) {

  const formData =
    new FormData();


  formData.append(
    "file",
    file
  );


  const response =
    await API.post(
      "/upload/",
      formData,
      {
        headers: {
          "Content-Type":
            "multipart/form-data"
        }
      }
    );


  return response.data;
}