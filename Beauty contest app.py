# -*- coding: utf-8 -*-
"""
Created on Thu Nov 13 12:04:10 2025

@author: vialb
"""

# beauty_contest_app.py
import streamlit as st
import hashlib

# Fonction pour générer le hash commit
def generate_commit(neoma_id, guess, nonce):
    value = f"{neoma_id}-{guess}-{nonce}"
    commit_hash = hashlib.sha256(value.encode()).hexdigest()
    return commit_hash

# Titre de l'app
st.title("Beauty Contest Commit-Reveal App")

st.header("Commit Phase")
neoma_id_commit = st.text_input("Enter your NEOMA ID for commit:")
guess_commit = st.number_input("Enter your guess (number):", min_value=0, step=1)
nonce_commit = st.text_input("Enter a secret nonce:")

if st.button("Commit"):
    if neoma_id_commit and guess_commit is not None and nonce_commit:
        commit_hash = generate_commit(neoma_id_commit, guess_commit, nonce_commit)
        st.success(f"Your commit hash is: {commit_hash}")
    else:
        st.warning("Please fill in all fields to commit.")

st.header("Reveal Phase")
neoma_id_reveal = st.text_input("Enter your NEOMA ID for reveal:")
guess_reveal = st.number_input("Enter your guess for reveal:", min_value=0, step=1, key="reveal_guess")
nonce_reveal = st.text_input("Enter your nonce for reveal:", key="reveal_nonce")

if st.button("Reveal"):
    if neoma_id_reveal and guess_reveal is not None and nonce_reveal:
        reveal_hash = generate_commit(neoma_id_reveal, guess_reveal, nonce_reveal)
        st.success(f"Your reveal hash is: {reveal_hash}")
        st.info("Compare this hash with your commit hash to verify your submission.")
    else:
        st.warning("Please fill in all fields to reveal.")