from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import OsteoporosisPrediction, Patient, Treatment, UserProfile
from .views import MODEL_FILES, build_input_dataframe, load_model

REPONSES = {
    'Age': 45, 'Gender': 'Female', 'Hormonal_Changes': 'Normal', 'Family_History': 'No',
    'Race_Ethnicity': 'Asian', 'Body_Weight': 'Normal', 'Calcium_Intake': 'Adequate',
    'Vitamin_D_Intake': 'Sufficient', 'Physical_Activity': 'Active', 'Smoking': 'No',
    'Alcohol_Consumption': 'None', 'Medical_Conditions': 'None', 'Medications': 'None',
    'Prior_Fractures': 'No', 'Model': 'cat',
}


class ModeleTests(TestCase):
    def test_absence_d_antecedent_n_est_pas_un_risque(self):
        ligne = build_input_dataframe(REPONSES).iloc[0]
        self.assertEqual(ligne['Medical_Risk'], 0)
        self.assertEqual(ligne['Medications'], 'Unknown')

    def test_les_quatre_modeles_repondent(self):
        X = build_input_dataframe(REPONSES)
        for cle in MODEL_FILES:
            with self.subTest(modele=cle):
                self.assertTrue(0 <= load_model(cle).predict_proba(X)[0][1] <= 1)


class AccesTests(TestCase):
    def utilisateur(self, nom, role):
        user = User.objects.create_user(nom)
        UserProfile.objects.create(user=user, role=role)
        return user

    def setUp(self):
        self.medecin = self.utilisateur('medecin', 'doctor')
        self.autre_medecin = self.utilisateur('autre_medecin', 'doctor')
        self.user = self.utilisateur('patient', 'patient')
        self.autre_user = self.utilisateur('autre_patient', 'patient')
        for user in (self.user, self.autre_user):
            Patient.objects.create(
                doctor=self.medecin, user=user, first_name='A', last_name='B', age=45, gender='Femme'
            )

    def passer_test(self):
        self.client.force_login(self.user)
        self.client.post(reverse('take_test'), REPONSES)
        return OsteoporosisPrediction.objects.get()

    def test_le_patient_voit_son_resultat(self):
        analyse = self.passer_test()
        self.assertEqual(self.client.get(reverse('test_result', args=[analyse.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('patient_dashboard')).status_code, 200)

    def test_un_autre_patient_ne_voit_pas_le_resultat(self):
        analyse = self.passer_test()
        self.client.force_login(self.autre_user)
        self.assertEqual(self.client.get(reverse('test_result', args=[analyse.pk])).status_code, 404)

    def test_un_autre_medecin_ne_peut_pas_traiter(self):
        analyse = self.passer_test()
        self.client.force_login(self.autre_medecin)
        reponse = self.client.post(reverse('add_treatment', args=[analyse.pk]), {'notes': 'x'})
        self.assertEqual(reponse.status_code, 404)

    def test_le_medecin_modifie_le_traitement_existant(self):
        analyse = self.passer_test()
        self.client.force_login(self.medecin)
        url = reverse('add_treatment', args=[analyse.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        for notes in ('premier avis', 'avis corrigé'):
            self.assertEqual(self.client.post(url, {'notes': notes}).status_code, 302)
        self.assertEqual(Treatment.objects.get().notes, 'avis corrigé')

    def test_pages_du_medecin(self):
        self.client.force_login(self.medecin)
        for nom in ('doctor_dashboard', 'patient_list', 'add_patient'):
            self.assertEqual(self.client.get(reverse(nom)).status_code, 200)

    def test_compteur_de_risques_eleves(self):
        analyse = self.passer_test()
        OsteoporosisPrediction.objects.filter(pk=analyse.pk).update(probability=80)
        self.client.force_login(self.medecin)
        self.assertEqual(self.client.get(reverse('doctor_dashboard')).context['high_risk'], 1)

    def test_creation_d_un_patient(self):
        self.client.force_login(self.medecin)
        self.client.post(reverse('add_patient'), {
            'username': 'nouveau', 'password': 'Motdepasse-de-test-1',
            'first_name': 'N', 'last_name': 'P', 'age': 60, 'gender': 'Femme',
        })
        self.assertEqual(Patient.objects.get(user__username='nouveau').doctor, self.medecin)

    def test_compte_sans_profil(self):
        self.client.force_login(User.objects.create_user('sans_profil'))
        self.assertEqual(self.client.get(reverse('home')).status_code, 200)

    def test_connexion_obligatoire(self):
        self.assertRedirects(self.client.get(reverse('patient_list')), reverse('login'))
