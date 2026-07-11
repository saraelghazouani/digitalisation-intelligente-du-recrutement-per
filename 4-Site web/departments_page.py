import streamlit as st

hide_streamlit_style = """ 
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

def main():
    st.title("Departments / Départements")

    # Département Informatique (IT) / IT Department
    st.subheader("1. Département Informatique (IT) / IT Department")
    st.write("""
    - **Gestion des Systèmes d'Information :** Gestion des systèmes informatiques et des infrastructures réseau pour assurer la continuité et la sécurité des opérations.
    - **Support Technique :** Assistance aux utilisateurs internes pour résoudre les problèmes informatiques et maintenir les systèmes en bon état de fonctionnement.
    """)
    st.write("""
    - **Information Systems Management:** Management of IT systems and network infrastructures to ensure operational continuity and security.
    - **Technical Support:** Providing internal user assistance to resolve IT issues and maintain systems in good working condition.
    """)

    # Département de Production / Production Department
    st.subheader("2. Département de Production / Production Department")
    st.write("""
    - **Fabrication :** Production des équipements électriques et des solutions de gestion de l’énergie, y compris les tableaux de distribution, les disjoncteurs, et autres produits industriels.
    - **Contrôle de Qualité :** Vérification et assurance de la qualité des produits fabriqués pour répondre aux normes et spécifications.
    """)
    st.write("""
    - **Manufacturing:** Production of electrical equipment and energy management solutions, including distribution boards, circuit breakers, and other industrial products.
    - **Quality Control:** Verification and assurance of product quality to meet standards and specifications.
    """)

    # Département Commercial et Marketing / Sales and Marketing Department
    st.subheader("3. Département Commercial et Marketing / Sales and Marketing Department")
    st.write("""
    - **Ventes :** Gestion des ventes et des relations avec les clients, y compris la prospection, les offres commerciales et la négociation des contrats.
    - **Marketing :** Développement des stratégies de marketing, gestion des campagnes publicitaires et promotion des produits et services.
    """)
    st.write("""
    - **Sales:** Managing sales and customer relationships, including prospecting, business offers, and contract negotiation.
    - **Marketing:** Developing marketing strategies, managing advertising campaigns, and promoting products and services.
    """)

    # Département de Recherche et Développement (R&D) / Research and Development (R&D) Department
    st.subheader("4. Département de Recherche et Développement (R&D) / Research and Development (R&D) Department")
    st.write("""
    - **Innovation :** Développement de nouveaux produits et technologies pour répondre aux besoins du marché et améliorer les offres existantes.
    - **Ingénierie :** Conception et optimisation des produits, ainsi que l'intégration de nouvelles technologies.
    """)
    st.write("""
    - **Innovation:** Developing new products and technologies to meet market needs and improve existing offerings.
    - **Engineering:** Designing and optimizing products, as well as integrating new technologies.
    """)

    # Département des Ressources Humaines (RH) / Human Resources Department
    st.subheader("5. Département des Ressources Humaines (RH) / Human Resources Department")
    st.write("""
    - **Gestion du Personnel :** Recrutement, formation, gestion des carrières et développement professionnel des employés.
    - **Administration du Personnel :** Gestion des aspects administratifs liés aux employés, tels que la paie, les avantages sociaux et les relations avec les syndicats.
    """)
    st.write("""
    - **Personnel Management:** Recruitment, training, career management, and professional development of employees.
    - **Personnel Administration:** Managing administrative aspects related to employees, such as payroll, benefits, and union relations.
    """)

    # Département de Finance et Comptabilité / Finance and Accounting Department
    st.subheader("6. Département de Finance et Comptabilité / Finance and Accounting Department")
    st.write("""
    - **Gestion Financière :** Supervision des finances de l'entreprise, y compris la comptabilité, la gestion des budgets et des prévisions financières.
    - **Contrôle de Gestion :** Analyse des performances financières et élaboration des rapports financiers.
    """)
    st.write("""
    - **Financial Management:** Supervising the company's finances, including accounting, budget management, and financial forecasting.
    - **Management Control:** Analyzing financial performance and preparing financial reports.
    """)

    # Département de Service Client et Support Technique / Customer Service and Technical Support Department
    st.subheader("7. Département de Service Client et Support Technique / Customer Service and Technical Support Department")
    st.write("""
    - **Support Client :** Gestion des demandes et des réclamations des clients, fourniture de services après-vente et assistance technique.
    - **Maintenance :** Services de maintenance préventive et corrective pour les équipements installés chez les clients.
    """)
    st.write("""
    - **Customer Support:** Managing customer inquiries and complaints, providing after-sales services, and technical support.
    - **Maintenance:** Providing preventive and corrective maintenance services for equipment installed at client sites.
    """)

    # Département Logistique et Supply Chain / Logistics and Supply Chain Department
    st.subheader("8. Département Logistique et Supply Chain / Logistics and Supply Chain Department")
    st.write("""
    - **Gestion des Stocks :** Gestion des stocks de produits et de pièces de rechange pour assurer la disponibilité des matériaux nécessaires à la production.
    - **Distribution :** Coordination des livraisons et gestion de la chaîne d'approvisionnement pour assurer une distribution efficace des produits finis.
    """)
    st.write("""
    - **Inventory Management:** Managing product and spare parts inventories to ensure availability of materials needed for production.
    - **Distribution:** Coordinating deliveries and managing the supply chain to ensure efficient distribution of finished products.
    """)

    # Département de Sécurité et Environnement / Safety and Environment Department
    st.subheader("9. Département de Sécurité et Environnement / Safety and Environment Department")
    st.write("""
    - **Sécurité :** Mise en œuvre et gestion des politiques de sécurité pour protéger les employés et les installations.
    - **Environnement :** Surveillance et gestion des pratiques environnementales pour minimiser l'impact de l'entreprise sur l'environnement.
    """)
    st.write("""
    - **Safety:** Implementing and managing safety policies to protect employees and facilities.
    - **Environment:** Monitoring and managing environmental practices to minimize the company's impact on the environment.
    """)

if __name__ == "__main__":
    main()
