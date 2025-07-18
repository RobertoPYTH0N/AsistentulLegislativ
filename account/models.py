from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.conf import settings
from tinymce.models import HTMLField

class MyAccountManager(BaseUserManager):
    def create_user (self, email, username, nume_prenume=None, statut=None, institutie=None, password=None):
        if not email:
            raise ValueError("Users must have an email address") 
        if not username:
            raise ValueError("Users must have an username")
        
        user = self.model( 
            email=self.normalize_email(email),
            username=username,
            nume_prenume=nume_prenume,
            statut=statut,
            institutie=institutie)
        
        user.set_password(password) 
        user.save(using=self._db) 
        return user
    
    def create_superuser(self, email, username, password):
        user = self.model(
            email=self.normalize_email(email), 
            username=username,
        )
        user.set_password(password)
        user.is_admin = True
        user.is_staff = True
        user.is_superuser = True
        user.save(using =self._db)
        return user


INSTITUTII = [
    # Instituții publice centrale (agenții, institute, ofici­i etc.)
    ("DIICOT", "Direcția de Investigare a Infracțiunilor de Criminalitate Organizată și Terorism"),
    ("ANS", "Agenția Națională pentru Sport"),
    ("ARIS", "Agenția Română pentru Investiții Străine"),
    ("ANIMMC", "Agenţia Naţională pentru Întreprinderi Mici şi Mijlocii şi Cooperaţie"),
    ("Agenția Nucleară", "Autoritatea Națională Nucleară"),
    ("ANAD", "Agenția Națională Anti-Doping"),
    ("INS", "Institutul Național de Statistică"),
    ("IICCR", "Institutul de Investigare a Crimelor Comunismului din România"),
    ("IGCTI", "Inspectoratul General pentru Comunicaţii şi Tehnologia Informaţiei"),
    ("ISC", "Inspectoratul de Stat în Construcţii"),
    ("ONPCSB", "Oficiul Naţional pentru Prevenire şi Combatere a Spălării Banilor"),
    ("OSIM", "Oficiul de Stat pentru Invenţii şi Mărci"),
    ("ORDA", "Oficiul Român pentru Drepturi de Autor"),
    ("OCSPS", "Oficiul Central de Stat pentru Probleme Speciale"),
    ("ORNIS", "Oficiul Registrului Naţional al Informaţiilor Secrete de Stat"),
    ("ORA", "Oficiul Român pentru Adopţii"),
    ("CNP", "Comisia Națională de Prognoză"),
    ("CNCAN", "Comisia Națională pentru Controlul Activităților Nucleare"),
    ("SRR", "Societatea Română de Radiodifuziune"),
    ("SRTv", "Societatea Română de Televiziune"),
    ("ANRS", "Administrația Națională a Rezervelor de Stat"),
    ("DGV", "Direcția Generală a Vămilor"),
    ("SSR1989", "Secretariatul de Stat pentru Problemele Revoluționarilor din Decembrie 1989"),
    ("PRIM", "Prim‑ministru al României"),
    ("MAI", "Ministerul Afacerilor Interne"),
    ("MAE", "Ministerul Afacerilor Externe"),
    ("MAPN", "Ministerul Apărării Naționale"),
    ("MFP", "Ministerul Finanțelor Publice"),
    ("MJ", "Ministerul Justiției"),
    ("MEEMA", "Ministerul Economiei, Digitalizării, Antreprenoriatului și Turismului"),
    ("MTI", "Ministerul Transporturilor și Infrastructurii"),
    ("MS", "Ministerul Sănătății"),
    ("MMFSS", "Ministerul Muncii, Familiei, Solidarității Sociale și Persoanelor Vârstnice"),
    ("MCMEDU", "Ministerul Culturii"),
    ("MEDDAR", "Ministerul Dezvoltării, Lucrărilor Publice și Administrației"),
    ("MADR", "Ministerul Agriculturii și Dezvoltării Rurale"),
    ("MENCS", "Ministerul Educației și Cercetării"),
    ("MINVE", "Ministerul Investițiilor și Proiectelor Europene"),
    ("MEP", "Ministerul Mediului, Apelor și Pădurilor"),
    ("ME", "Ministerul Energiei"),
    # Instituții publice centrale și agenții
    ("ANFP", "Agenția Națională a Funcționarilor Publici"),
    ("INA", "Institutul Național de Administrație"),
    ("ANRS", "Administrația Națională a Rezervelor de Stat"),
    ("CNPP", "Casa Națională de Pensii Publice"),
    ("ANOFM", "Agenția Națională pentru Ocuparea Forței de Muncă"),
    ("ANPD", "Autoritatea Națională pentru Persoanele cu Handicap"),
    ("ANPDCA", "Autoritatea Națională pentru Protecția Drepturilor Copilului și Adopție"),
    ("ANPIS", "Agenția Națională pentru Plăți și Inspecție Socială"),
    ("ANES", "Agenția Națională pentru Egalitatea de Șanse între Femei și Bărbați"),
    ("INSPEC", "Inspecția Muncii și Inspectoratele Teritoriale de Muncă"),
    ("CNPSUCE", "Comisia Națională de Strategie și Prognoză"),
    ("CNCAN", "Comisia Națională pentru Controlul Activităților Nucleare"),
    ("CNCD", "Consiliul Național pentru Combaterea Discriminării"),
    ("ANAD", "Agenția Națională Anti‑Doping"),
    ("ANS", "Agenția Națională pentru Sport"),
    ("OSIM", "Oficiul de Stat pentru Invenții și Mărci"),
    ("ONPCSB", "Oficiul Național de Prevenire și Combatere a Spălării Banilor"),
    ("ANDRAD", "Agenția Nucleară și pentru Deșeuri Radioactive"),
    ("AvP", "Avocatul Poporului"),
    ("BNR", "Banca Națională a României"),
    ("SGG", "Secretariatul General al Guvernului"),
    ("CSM", "Consiliul Superior al Magistraturii"),
    ("ICCJ", "Înalta Curte de Casaţie şi Justiţie"),
    ("CCR", "Curtea Constituţională"),
    ("CameraD", "Camera Deputaților"),
    ("Senat", "Senatul României"),
    # Alte agenții din listă centrală
    ("ANFOR", "Autoritatea Națională pentru Formare Profesională Inițială în Sistem Dual"),
    ("ADIG", "Agenția Pentru Digitalizarea României"),
    ("Aeroclub", "Aeroclubul României"),
    ("AFI", "Administrația Fondului Imobiliar"),
    ("APiete", "Administrația Piețelor"),
    ("AFContribM", "Administrația Fiscală pentru Contribuabili Mijlocii"),
    ("AvPref", "Administrația Prezidențială"),

    # Universități publice (lista include principalele 30+ instituții)
    ("UBB", "Universitatea Babeș‑Bolyai din Cluj‑Napoca"),
    ("UPB", "Universitatea Politehnica din București"),
    ("UAIC", "Universitatea „Alexandru Ioan Cuza” din Iași"),
    ("UB", "Universitatea din București"),
    ("ASE", "Academia de Studii Economice din București"),
    ("UVT", "Universitatea de Vest din Timișoara"),
    ("UNITBV", "Universitatea Transilvania din Brașov"),
    ("UTCN", "Universitatea Tehnică din Cluj‑Napoca"),
    ("UTI", "Universitatea Tehnică „Gheorghe Asachi” din Iași"),
    ("UPT", "Universitatea Politehnica din Timișoara"),
    ("USV", "Universitatea „Ștefan cel Mare” din Suceava"),
    ("UDJG", "Universitatea „Dunărea de Jos” din Galați"),
    ("ULBS", "Universitatea „Lucian Blaga” din Sibiu"),
    ("UCV", "Universitatea din Craiova"),
    ("UOC", "Universitatea „Ovidius” din Constanța"),
    ("UO", "Universitatea din Oradea"),
    ("UMF Târgu Mureș", "Universitatea de Medicină, Farmacie, Științe și Tehnologie „George Emil Palade” din Târgu Mureș"),
    ("UMF Cluj", "Universitatea de Medicină și Farmacie „Iuliu Hațieganu” din Cluj‑Napoca"),
    ("UAB", "Universitatea „1 Decembrie 1918” din Alba Iulia"),
    ("USAMV București", "Universitatea de Științe Agronomice și Medicină Veterinară din București"),
    ("USAMV Cluj", "Universitatea de Științe Agricole și Medicină Veterinară din Cluj‑Napoca"),
    ("UPitesti", "Centrul Universitar Pitești"),
    ("UMF Carol Davila", "Universitatea de Medicină și Farmacie „Carol Davila” din București"),
    ("UMF Iași", "Universitatea de Medicină și Farmacie „Grigore T. Popa” din Iași"),
    ("UNSAP", "Școala Națională de Studii Politice și Administrative din București"),
    ("UTCB", "Universitatea Tehnică de Construcții din București"),
    ("UV Bacău", "Universitatea „Vasile Alecsandri” din Bacău"),
    ("UAUIM", "Universitatea de Arhitectură şi Urbanism „Ion Mincu” din București"),
    ("UNARB", "Universitatea Națională de Arte din București"),
    ("UAD Cluj", "Universitatea de Artă și Design din Cluj‑Napoca"),
    ("UNEFSC", "Universitatea Națională de Educație Fizică și Sport din București"),
    ("SNSPA", "Școala Națională de Studii Politice și Administrative"),
]

STATUT_CHOICES = [
    ('nebugetar', 'Nu sunt bugetar/student'),
    ('bugetar', 'Sunt bugetar/student'),
]

class Account(AbstractBaseUser):
    email = models.EmailField(verbose_name="email", max_length=60, unique=True,)
    username=models.CharField(max_length=30, unique=True)
    date_joined = models.DateTimeField(verbose_name="date joined", auto_now_add=True)
    last_login = models.DateTimeField (verbose_name="last login", auto_now_add=True)
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=False)
    nume_prenume = models.CharField(max_length=50)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='nebugetar')
    institutie = models.CharField(max_length=100, choices=INSTITUTII, blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    objects = MyAccountManager()

    def __str__(self):
        return self.email
    
    def has_perm(self, perm, obj=None):
        return self.is_admin
    
    def has_module_perms(self, app_label):
        return True
    

ADOPTAT_DE_CHOICES = [
    ('central', 'Autoritate centrală'),
    ('local', 'Autoritate locală'),
]

class Lege(models.Model):
    denumire = models.CharField(max_length=1000)
    continut = HTMLField()
    data_intrarii_in_vigoare = models.DateField()
    data_iesirii_din_vigoare = models.DateField(null=True, blank=True)
    in_vigoare = models.CharField(max_length=10, choices=[('da', 'In vigoare'), ('nu', 'Nu e in vigoare')], null=True, blank=True)
    autoritate_emitenta = models.CharField(max_length=255)
    uat = models.CharField(max_length=255, help_text="Unitatea administrativ-teritorială")
    adoptat_de = models.CharField(max_length=10, choices=ADOPTAT_DE_CHOICES)

    def __str__(self):
        return self.denumire
    

class LegeSalvata(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    lege = models.ForeignKey('Lege', on_delete=models.CASCADE)
    data_adaugare = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'lege')  # Nu permite salvarea dublă

    def __str__(self):
        return f"{self.user.email} a salvat {self.lege.denumire}"