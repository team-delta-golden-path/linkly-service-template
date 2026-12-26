package main

import (
	"fmt"
	"log"
	"net/http"
)

func home(w http.ResponseWriter, r *http.Request) {
	fmt.Fprintln(w, "Your Go service is live. Edit main.go to start building.")
}

func healthz(w http.ResponseWriter, r *http.Request) {
	fmt.Fprintln(w, "ok")
}

func main() {
	http.HandleFunc("/{$}", home)
	http.HandleFunc("/healthz", healthz)

	log.Println("listening on port 8080")
	log.Fatal(http.ListenAndServe(":8080", nil))
}
