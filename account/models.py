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
    ("ADIG", "Agenția Pentru Digitalizarea României"),
    ("AFContribM", "Administrația Fiscală pentru Contribuabili Mijlocii"),
    ("AFI", "Administrația Fondului Imobiliar"),
    ("ANAD", "Agenția Națională Anti‑Doping"),
    ("ANES", "Agenția Națională pentru Egalitatea de Șanse între Femei și Bărbați"),
    ("ANFOR", "Autoritatea Națională pentru Formare Profesională Inițială în Sistem Dual"),
    ("ANFP", "Agenția Națională a Funcționarilor Publici"),
    ("ANIMMC", "Agenția Națională pentru Întreprinderi Mici și Mijlocii și Cooperație"),
    ("ANOFM", "Agenția Națională pentru Ocuparea Forței de Muncă"),
    ("ANPD", "Autoritatea Națională pentru Persoanele cu Handicap"),
    ("ANPDCA", "Autoritatea Națională pentru Protecția Drepturilor Copilului și Adopție"),
    ("ANPIS", "Agenția Națională pentru Plăți și Inspecție Socială"),
    ("ANRS", "Administrația Națională a Rezervelor de Stat"),
    ("ANS", "Agenția Națională pentru Sport"),
    ("ANT", "Agenția Națională de Turism"),
    ("ANDRAD", "Agenția Nucleară și pentru Deșeuri Radioactive"),
    ("APiete", "Administrația Piețelor"),
    ("ARIS", "Agenția Română pentru Investiții Străine"),
    ("ASE", "Academia de Studii Economice din București"),
    ("AvP", "Avocatul Poporului"),
    ("AvPref", "Administrația Prezidențială"),
    ("BNR", "Banca Națională a României"),
    ("CameraD", "Camera Deputaților"),
    ("CNCAN", "Comisia Națională pentru Controlul Activităților Nucleare"),
    ("CNCD", "Consiliul Național pentru Combaterea Discriminării"),
    ("CNPP", "Casa Națională de Pensii Publice"),
    ("CNPSUCE", "Comisia Națională de Strategie și Prognoză"),
    ("CNP", "Comisia Națională de Prognoză"),
    ("CCR", "Curtea Constituțională"),
    ("CSM", "Consiliul Superior al Magistraturii"),
    ("DGV", "Direcția Generală a Vămilor"),
    ("DIICOT", "Direcția de Investigare a Infracțiunilor de Criminalitate Organizată și Terorism"),
    ("ICCJ", "Înalta Curte de Casație și Justiție"),
    ("IGCTI", "Inspectoratul General pentru Comunicații și Tehnologia Informației"),
    ("IICCR", "Institutul de Investigare a Crimelor Comunismului din România"),
    ("INA", "Institutul Național de Administrație"),
    ("INS", "Institutul Național de Statistică"),
    ("INSPEC", "Inspecția Muncii și Inspectoratele Teritoriale de Muncă"),
    ("ISC", "Inspectoratul de Stat în Construcții"),
    ("MAE", "Ministerul Afacerilor Externe"),
    ("MAI", "Ministerul Afacerilor Interne"),
    ("MADR", "Ministerul Agriculturii și Dezvoltării Rurale"),
    ("MAPN", "Ministerul Apărării Naționale"),
    ("MCMEDU", "Ministerul Culturii"),
    ("ME", "Ministerul Energiei"),
    ("MEEMA", "Ministerul Economiei, Digitalizării, Antreprenoriatului și Turismului"),
    ("MENCS", "Ministerul Educației și Cercetării"),
    ("MEP", "Ministerul Mediului, Apelor și Pădurilor"),
    ("MF", "Ministerul Finanțelor"),
    ("MFP", "Ministerul Finanțelor Publice"),
    ("MINVE", "Ministerul Investițiilor și Proiectelor Europene"),
    ("MJ", "Ministerul Justiției"),
    ("MMFSS", "Ministerul Muncii, Familiei, Solidarității Sociale și Persoanelor Vârstnice"),
    ("MS", "Ministerul Sănătății"),
    ("MTI", "Ministerul Transporturilor și Infrastructurii"),
    ("OCSPS", "Oficiul Central de Stat pentru Probleme Speciale"),
    ("ONPCSB", "Oficiul Național pentru Prevenire și Combatere a Spălării Banilor"),
    ("ORA", "Oficiul Român pentru Adopții"),
    ("ORDA", "Oficiul Român pentru Drepturi de Autor"),
    ("ORNIS", "Oficiul Registrului Național al Informațiilor Secrete de Stat"),
    ("OSIM", "Oficiul de Stat pentru Invenții și Mărci"),
    ("PRIM", "Prim-ministru al României"),
    ("SDP", "Serviciul de Documentare Parlamentară"),
    ("Senat", "Senatul României"),
    ("SGG", "Secretariatul General al Guvernului"),
    ("SNSPA", "Școala Națională de Studii Politice și Administrative"),
    ("SRR", "Societatea Română de Radiodifuziune"),
    ("SRTv", "Societatea Română de Televiziune"),
    ("SSR1989", "Secretariatul de Stat pentru Problemele Revoluționarilor din Decembrie 1989"),
    ("UAIC", "Universitatea „Alexandru Ioan Cuza” din Iași"),
    ("UAB", "Universitatea „1 Decembrie 1918” din Alba Iulia"),
    ("UAD Cluj", "Universitatea de Artă și Design din Cluj-Napoca"),
    ("UB", "Universitatea din București"),
    ("UBB", "Universitatea Babeș-Bolyai din Cluj-Napoca"),
    ("UCV", "Universitatea din Craiova"),
    ("UDJG", "Universitatea „Dunărea de Jos” din Galați"),
    ("UEFS", "Universitatea de Educație Fizică și Sport"),
    ("UMF Carol Davila", "Universitatea de Medicină și Farmacie „Carol Davila” din București"),
    ("UMF Cluj", "Universitatea de Medicină și Farmacie „Iuliu Hațieganu” din Cluj-Napoca"),
    ("UMF Iași", "Universitatea de Medicină și Farmacie „Grigore T. Popa” din Iași"),
    ("UMF Târgu Mureș", "Universitatea de Medicină, Farmacie, Științe și Tehnologie „George Emil Palade” din Târgu Mureș"),
    ("UNARB", "Universitatea Națională de Arte din București"),
    ("UNEFSC", "Universitatea Națională de Educație Fizică și Sport din București"),
    ("UNSAP", "Școala Națională de Studii Politice și Administrative din București"),
    ("UPB", "Universitatea Politehnica din București"),
    ("UPitești", "Centrul Universitar Pitești"),
    ("UPT", "Universitatea Politehnica din Timișoara"),
    ("UR", "Universitatea Româno-Americană"),
    ("USAMV București", "Universitatea de Științe Agronomice și Medicină Veterinară din București"),
    ("USAMV Cluj", "Universitatea de Științe Agricole și Medicină Veterinară din Cluj-Napoca"),
    ("USV", "Universitatea „Ștefan cel Mare” din Suceava"),
    ("UTCB", "Universitatea Tehnică de Construcții din București"),
    ("UTCN", "Universitatea Tehnică din Cluj-Napoca"),
    ("UTI", "Universitatea Tehnică „Gheorghe Asachi” din Iași"),
    ("UV Bacău", "Universitatea „Vasile Alecsandri” din Bacău"),
    ("UVT", "Universitatea de Vest din Timișoara")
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

DOMENIU = [
    ('General valabil','General valabil'),
    ('Administrativ','Administrație publică'),
    ('Parcuri/Grădini','Parcuri și grădini'),
    ('Păduri/Ape','Păduri și Ape')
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
    domeniu = models.CharField(max_length=100, choices=DOMENIU, blank=True)

    def __str__(self):
        return self.denumire
    

class LegeSalvata(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    lege = models.ForeignKey('Lege', on_delete=models.CASCADE)
    data_adaugare = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'lege')

    def __str__(self):
        return f"{self.user.email} a salvat {self.lege.denumire}"