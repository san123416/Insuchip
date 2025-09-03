import mariadb
import csv

#Connection objects
try:
    db = mariadb.connect(
        host="localhost",
        user="root",
        password="root",
        database="glucose_level"
    )
    cursor = db.cursor()
    print("Database connection successful!")
except mariadb.Error as e:
    print(f"Error connecting to the database: {e}")

l=['delete from history;','delete from type1;','delete from type2;','delete from typeg;','delete from patient;']
for i in range (0,len(l)):
    cursor.execute(l[i])
    db.commit()

def input_history(type,patient_id,height,weight,heart,temp,trimester,insulin,oxygen):
    query_history='insert into history values(?,?,?,?,?,?,?,?,?);'
    cursor.execute(query_history,(type,patient_id,height,weight,heart,temp,trimester,insulin,oxygen))
    db.commit()

def input_patient(patient_id,name,doctor,phn,age,type,sex):
    query_patient='insert into patient values (?,?,?,?,?,?,?);'
    cursor.execute(query_patient,(patient_id,name,doctor,phn,age,type,sex))
    db.commit()

def input_type1(type,age,patient_id,insulin,oxygen,heart):
    query_type1='insert into type1(type,age,patient_id,insulin,oxygen,heart) values (?,?,?,?,?,?);'
    cursor.execute(query_type1,(type,age,patient_id,insulin,oxygen,heart))
    db.commit()

def input_type2(type,age,patient_id,insulin,oxygen,heart):
    query_type2='insert into type2(type,age,patient_id,insulin,oxygen,heart) values (?,?,?,?,?,?);'
    cursor.execute(query_type2,(type,age,patient_id,insulin,oxygen,heart))
    db.commit()

def input_typeg(type,age,patient_id,insulin,oxygen,heart,trimester):
    query_typeg='insert into typeg(type,age,patient_id,insulin,oxygen,heart,trimester) values(?,?,?,?,?,?,?);'
    cursor.execute(query_typeg,(type,age,patient_id,insulin,oxygen,heart,trimester))
    db.commit()

#Read data in file
rows=[]
with open("patient(2).csv", newline="") as f:
    reader = list(csv.reader(f))

rows = reader[1:]   # skip first row

for i in rows:
    patient_id=int(i[0])
    name=str(i[1])
    sex=str(i[2])
    phn=int(i[3])
    age=int(i[4])
    doctor=str(i[5])
    type=str(i[6])
    trimester=int(i[7])
    heart=int(i[8])
    weight=float(i[9])
    height=float(i[10])
    temp=float(i[11])
    insulin=float(i[12])
    oxygen=float(i[13])
    input_patient(patient_id,name,doctor,phn,age,type,sex)
    input_history(type,patient_id,height,weight,heart,temp,trimester,insulin,oxygen)
    if type=='1':
        input_type1(type,age,patient_id,insulin,oxygen,heart)
    elif type=='2':
        input_type2(type,age,patient_id,insulin,oxygen,heart)
    else:
        input_typeg(type,age,patient_id,insulin,oxygen,heart,trimester)

class risk_analysis:
    def extract_info1():
       cursor.execute("select patient_id,type,age,insulin,oxygen,heart,trimester from type1;")
       nested_list = [list(row) for row in cursor.fetchall()]
       cursor.execute("select patient_id,type,age,insulin,oxygen,heart,trimester from type2;")
       nested_list+=[list(row) for row in cursor.fetchall()]
       cursor.execute("select patient_id,type,age,insulin,oxygen,heart,trimester from typeg;")
       nested_list+=[list(row) for row in cursor.fetchall()]
       return nested_list


    @staticmethod
    def update_risk(patient_id,type,risk):
        if type=='1':
            query_update='update type1 set risk=? where patient_id=?;'
        elif type=='2':
            query_update='update type2 set risk=? where patient_id=?;'
        elif type=='gestational':
            query_update='update typeg set risk=? where patient_id=?;'
        cursor.execute(query_update,(risk,patient_id))
        db.commit()

    @staticmethod
    def risk(k):
        for i in range(len(k)):
            patient_id=k[i][0]
            type=k[i][1]
            age=k[i][2]
            insulin=k[i][3]
            oxygen=k[i][4]
            heart=k[i][5]
            trimester=k[i][6]
            risk=''
            if age<=12 and type=='1':
                if 2<=insulin<=10 and 95<=oxygen<=100 and 70<=heart<=120:
                    risk='Safe'
                elif 10<=insulin<=15 or insulin<2 or 90<=oxygen<=94 or 70<=heart<=120:
                    risk='Watch'
                elif insulin<.5 or insulin>15 or 85<=oxygen<=89 or heart<60 or heart>130:
                    risk='Danger'
                else:
                    risk='Extreme Danger'
                risk_analysis.update_risk(patient_id,type,risk)
            elif 13<=age<=18 and type=='1':
                if 2<=insulin<=15 and 95<=oxygen<=100 and 60<=heart<=100:
                    risk='Safe'
                elif 15<=insulin<=19 or insulin<2 or 90<=oxygen<=94 or 50<=heart<=59 or 101<=heart<=110:
                    risk='Watch'
                elif insulin<1.5 or insulin>19 or 85<=oxygen<=89 or heart<50 or heart>110:
                    risk='Danger'
                else:
                    risk='Extreme Danger'
                risk_analysis.update_risk(patient_id,type,risk)
            elif 19<=age<=60 and type=='1':
                if 2<=insulin<=20 and 95<=oxygen<=100 and 60<=heart<=100:
                    risk='Safe'
                elif 20<=insulin<=25 or insulin<2 or 90<=oxygen<=94 or 50<=heart<=59 or 101<=heart<=110:
                    risk='Watch'
                elif insulin<1.5 or insulin>25 or 85<=oxygen<=89 or heart<50 or heart>110:
                    risk='Danger'
                else:
                    risk='Extreme Danger'
                risk_analysis.update_risk(patient_id,type,risk)
            elif age<60 and type=='1':
                if 3<=insulin<=20 and 94<=oxygen<=98 and 60<=heart<=100:
                    risk='Safe'
                elif 20<=insulin<=25 or insulin<3 or 89<=oxygen<=93 or 55<=heart<=59 or 101<=heart<=110:
                    risk='Watch'
                elif insulin<2 or insulin>25 or 85<=oxygen<=88 or heart<55 or heart>110:
                    risk='Danger'
                else:
                    risk='Extreme Danger'
                risk_analysis.update_risk(patient_id,type,risk)
            elif age >= 6 and age <=12 and type=='2':
                if insulin <= 20 and 95<=oxygen<=100 and 70<=heart<=120:
                    risk = "Safe"
                elif insulin <=30 or 90<=oxygen<=94 or 70<=heart<=120:
                    risk = "Watch"
                elif insulin <=45 or 85<=oxygen<=89 or heart<60 or heart>130:
                    risk = "Danger"
                else:
                    risk = "Extreme Danger"
                risk_analysis.update_risk(patient_id,type,risk)
            elif age >=13 or age <= 19 and type=='2':
                if insulin <=25 and 95<=oxygen<=100 and 60<=heart<=100:
                    risk = "Safe"
                elif insulin <=35 or 90<=oxygen<=94 or 50<=heart<=59 or 101<=heart<=110:
                    risk = "Watch"
                elif insulin <=50 or 85<=oxygen<=89 or heart<50 or heart>110:
                    risk = "Danger"
                else:
                    risk = "Extreme Danger"
                risk_analysis.update_risk(patient_id,type,risk)
            elif age >=20 or age <=59 and type=='2':
                if insulin <=25 and 95<=oxygen<=100 and 60<=heart<=100:
                    risk = "Safe"
                elif insulin <=40 or 90<=oxygen<=94 or 50<=heart<=59 or 101<=heart<=110:
                    risk = "Watch"
                elif insulin <=60 or 85<=oxygen<=89 or heart<50 or heart>110:
                    risk = "Danger"
                else:
                    risk = "Extreme Danger"
                risk_analysis.update_risk(patient_id,type,risk)
            elif age > 60 and type=='2':
                if insulin <=20 and 94<=oxygen<=98 and 60<=heart<=100:
                    risk = "Safe"
                elif insulin <=40 or 89<=oxygen<=93 or 55<=heart<=59 or 101<=heart<=110:
                    risk = "Watch"
                elif insulin <=60 or 85<=oxygen<=88 or heart<55 or heart>110:
                    risk = "Danger"
                else:
                    risk = "Extreme Danger"
                risk_analysis.update_risk(patient_id,type,risk)
            elif trimester == 1 and type=='gestational':
                if 2 <= insulin <= 12 and 70 <= heart <=90 and 96 <= oxygen <= 100:
                    risk = "Safe"
                elif 12<= insulin <= 15 or insulin <2 or 65 <= heart <=69 or 91<=heart<=100 or 94<=oxygen<=95:
                    risk = "Watch"
                elif insulin<1.5 or insulin>15 or heart <65 or heart >100 or 90<= oxygen <=93:
                    risk = "Danger"
                elif insulin <1 or insulin >25 or heart <55 or heart >120 or oxygen <90:
                    risk = "Extreme Danger"
                else:
                    pass
                risk_analysis.update_risk(patient_id,type,risk)
            elif trimester==2 and type=='gestational':
                if 3<=insulin<=14 and 75<=heart<=95 and 96<=oxygen<=100:
                    risk='Safe'
                elif 14<=insulin<=18 or insulin<3 or 70<=heart<=74 or 96<=heart<=105 or 94<=oxygen<=95:
                    risk='Watch'
                elif insulin<=2 or insulin>18 or heart<70 or heart>105 or 90<=oxygen<=93:
                    risk='Danger'
                else:
                    risk='Extreme Danger'
                risk_analysis.update_risk(patient_id,type,risk)
            elif trimester==3 and type=='gestational':
                if 4<=insulin<=16 and 80<=heart<=100 and 95<=oxygen<=100:
                    risk='Safe'
                elif 16<=insulin<=20 or insulin<4 or 75<=heart<=79 or 101<=heart<=110 or 93<=oxygen<=94:
                    risk='Watch'
                elif insulin<3 or insulin>20 or heart<75 or heart>110 or 88<=oxygen<=92:
                    risk='Danger'
                else:
                    risk='Extreme Danger'
                risk_analysis.update_risk(patient_id,type,risk)
            else:
                pass
                    
risk_analysis.risk(risk_analysis.extract_info1())


#Front end
import pygame
import sys

# --- You already have these ---
# db = mariadb.connect(...)
# cursor = db.cursor()

pygame.init()

# --- Screen setup ---
WIDTH, HEIGHT = 1200, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Patient Management System")

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
LIGHT_BLUE = (173, 216, 230)
BLUE = (100, 149, 237)
RED = (200, 0, 0)

# --- Fonts ---
font = pygame.font.Font(None, 40)

# --- Input Box (Page 1) ---
input_box = pygame.Rect(500, 250, 200, 50)
active = False
user_text = ""

# --- Pages ---
PAGE_INPUT = "input"
PAGE_MENU = "menu"
PAGE_DETAILS = "details"
PAGE_HISTORY = "history"
PAGE_GLUCOSE = "glucose"
PAGE_RISK_LEVELS = "risk_levels"

try:
    risk_bg = pygame.image.load("risk_background.jpg")
    risk_bg = pygame.transform.scale(risk_bg, (WIDTH, HEIGHT))
except:
    # fallback background if image not found
    risk_bg = pygame.Surface((WIDTH, HEIGHT))
    risk_bg.fill((50, 50, 50))

# Common background for all pages except risk_level
try:
    common_bg = pygame.image.load("bg.jpg")
    common_bg = pygame.transform.scale(common_bg, (WIDTH, HEIGHT))
except:
    # fallback if image not found
    common_bg = pygame.Surface((WIDTH, HEIGHT))
    common_bg.fill((240, 240, 240))  # light gray



current_page = PAGE_INPUT
patient_id = None  # store entered patient_id


# --- Fetch patient details from DB ---
def get_patient_details(pid):
    cursor.execute(
        "SELECT patient_id, name, age, doctor, phn, type, sex FROM patient WHERE patient_id = %s",
        (pid,)
    )
    row = cursor.fetchone()
    return list(row) if row else None

def draw_risk_levels():
    screen.blit(risk_bg, (0, 0))
    # Optional: overlay text
    title_font = pygame.font.Font(None, 80)
    '''text = title_font.render("Risk Levels", True, (255, 255, 255))
    text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(text, text_rect)'''
    instruction_font = pygame.font.Font(None, 40)
    instr_text = instruction_font.render("Press Space to continue...", True, (0,0,0))
    instr_rect = instr_text.get_rect(center=(600,20))
    screen.blit(instr_text, instr_rect)

# --- Draw patient details page ---
def draw_patient_details(pid):

    patient_row = get_patient_details(pid)

    if patient_row:
        labels = ["ID", "Name", "Age", "Doctor", "Phone", "Type", "Sex"]

        title = font.render("Patient Details", True, BLACK)
        screen.blit(title, (500, 80))

        for i, (label, value) in enumerate(zip(labels, patient_row)):
            line = font.render(f"{label}: {value}", True, BLACK)
            screen.blit(line, (500, 150 + i * 50))
    else:
        error_text = font.render("Patient not found!", True, RED)
        screen.blit(error_text, (500, 250))

    
def draw_history(patient_id):

    # Fetch history data
    cursor.execute(
        "SELECT type, patient_id, height, weight, heart, temp, trimester, insulin, oxygen "
        "FROM history WHERE patient_id=?", (patient_id,))
    data = cursor.fetchall()

    if not data:
        error_text = font.render("No History data found for this patient.", True, (200, 0, 0))
        error_rect = error_text.get_rect(center=(1200//2, 300))
        screen.blit(error_text, error_rect)
        return

    # Display patient_id and type on top
    patient_type = data[0][0]
    top_text = font.render(f"Patient ID: {patient_id}    Type: {str(patient_type).capitalize()}", True, BLACK)
    screen.blit(top_text, (1200//2 - top_text.get_width()//2, 50))

    # Columns for the table (excluding patient_id and type)
    columns = ["Height", "Weight", "Heart", "Temp", "Trimester", "Insulin", "Oxygen"]

    # Table layout
    table_start_x = 50
    table_start_y = 100
    table_width = 1200 - 2*table_start_x
    row_height = 50

    # Assign column widths (Trimester wider)
    col_widths = []
    for col in columns:
        if col == "Trimester":
            col_widths.append(int(table_width * 0.15))
        else:
            col_widths.append(int((table_width - 0.15*table_width) / (len(columns) - 1)))

    # Draw headers
    current_x = table_start_x
    for i, col_name in enumerate(columns):
        rect = pygame.Rect(current_x, table_start_y, col_widths[i], row_height)
        pygame.draw.rect(screen, BLUE, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)
        header_text = font.render(col_name, True, WHITE)
        text_rect = header_text.get_rect(center=rect.center)
        screen.blit(header_text, text_rect)
        current_x += col_widths[i]

    # Draw rows
    for r, row in enumerate(data):
        current_x = table_start_x
        for i, col_name in enumerate(columns):
            rect = pygame.Rect(current_x, table_start_y + (r+1)*row_height, col_widths[i], row_height)
            pygame.draw.rect(screen, LIGHT_BLUE if r % 2 == 0 else WHITE, rect)
            pygame.draw.rect(screen, BLACK, rect, 1)

            value_index = i + 2  # Skip type and patient_id in row
            value = row[value_index]

            if col_name == "Trimester" and value == 0:
                value = "NA"

            value_text = font.render(str(value), True, BLACK)
            text_rect = value_text.get_rect(center=rect.center)
            screen.blit(value_text, text_rect)

            current_x += col_widths[i]


# Draw Glucose Level page
def draw_glucose_level(patient_id):

    # Fetch data
    cursor.execute("SELECT type, age, patient_id, insulin, oxygen, heart, risk, trimester FROM type1 WHERE patient_id=?", (patient_id,))
    data1 = cursor.fetchall()
    cursor.execute("SELECT type, age, patient_id, insulin, oxygen, heart, risk, trimester FROM type2 WHERE patient_id=?", (patient_id,))
    data2 = cursor.fetchall()
    cursor.execute("SELECT type, age, patient_id, insulin, oxygen, heart, risk, trimester FROM typeg WHERE patient_id=?", (patient_id,))
    dataG = cursor.fetchall()
    
    data = list(data1) + list(data2) + list(dataG)

    if not data:
        error_text = font.render("No Glucose data found for this patient.", True, (200, 0, 0))
        error_rect = error_text.get_rect(center=(1200//2, 300))
        screen.blit(error_text, error_rect)
        return

    # Display patient info as text
    for idx, row in enumerate(data):
        info_text = font.render(f"Patient ID: {row[2]}   Age: {row[1]}   Type: {row[0]}", True, BLACK)
        info_rect = info_text.get_rect(center=(1200//2, 50 + idx * 30))
        screen.blit(info_text, info_rect)

    # Table columns
    columns = ["Insulin", "Oxygen", "Heart", "Risk"]
    show_trimester = any(row[0] == 'gestational' for row in data)
    if show_trimester:
        columns.append("Trimester")

    # Table layout
    table_start_x = 80  # increased width margin
    table_start_y = 150
    table_width = 1200 - 2*table_start_x
    col_widths = []

    # Assign column widths (Risk column wider)
    for col in columns:
        if col == "Risk":
            col_widths.append(int(table_width * 0.35))
        else:
            col_widths.append(int((table_width - 0.35*table_width) / (len(columns)-1)))

    row_height = 60  # increased row height

    # Draw headers
    current_x = table_start_x
    for i, col_name in enumerate(columns):
        rect = pygame.Rect(current_x, table_start_y, col_widths[i], row_height)
        pygame.draw.rect(screen, BLUE, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)
        header_text = font.render(col_name, True, WHITE)
        text_rect = header_text.get_rect(center=rect.center)
        screen.blit(header_text, text_rect)
        current_x += col_widths[i]

    # Draw rows
    for r, row in enumerate(data):
        current_x = table_start_x
        for i, col_name in enumerate(columns):
            rect = pygame.Rect(current_x, table_start_y + (r+1)*row_height, col_widths[i], row_height)
            pygame.draw.rect(screen, LIGHT_BLUE if r%2==0 else WHITE, rect)
            pygame.draw.rect(screen, BLACK, rect, 1)

            value_index = i + 3  # Skip patient_id, age, type
            value = row[value_index] if value_index < len(row) else "N/A"
            if col_name == "Trimester" and value == 0:
                value = "NA"
            value_text = font.render(str(value), True, BLACK)
            text_rect = value_text.get_rect(center=rect.center)
            screen.blit(value_text, text_rect)

            current_x += col_widths[i]


# --- Draw menu page ---
def draw_menu(selected_patient_id=None):
    options = ["Patient details", "History", "Glucose level"]
    rects = []

    # Draw the rectangles
    for i, text in enumerate(options):
        rect = pygame.Rect(250, 100 + i * 150, 700, 100)  # wide for 1200px screen
        pygame.draw.rect(screen, BLUE, rect, border_radius=10)
        txt = font.render(text, True, WHITE)
        txt_rect = txt.get_rect(center=rect.center)
        screen.blit(txt, txt_rect)
        rects.append((rect, text))

    # Display risk at bottom
    if selected_patient_id is not None:
        risk_value = None
        for table in ["type1", "type2", "typeg"]:
            cursor.execute(f"SELECT risk FROM {table} WHERE patient_id=?", (selected_patient_id,))
            result = cursor.fetchone()
            if result and result[0]:
                risk_value = result[0]
                break

        risk_display = risk_value if risk_value else "Not available"
        risk_text = font.render(f"Risk = {risk_display}", True, (200, 0, 0))
        risk_rect = risk_text.get_rect(center=(1200 // 2, 50))  # Bottom of screen
        screen.blit(risk_text, risk_rect)

    return rects


# --- Main loop ---
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Page 1: Input patient_id
        if current_page == PAGE_INPUT:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_box.collidepoint(event.pos):
                    active = True
                else:
                    active = False
            if event.type == pygame.KEYDOWN:
                if current_page == PAGE_INPUT and active:
                    if event.key == pygame.K_RETURN:
                        if user_text.isdigit():
                            patient_id = int(user_text)
                            current_page = PAGE_RISK_LEVELS
                    elif event.key == pygame.K_BACKSPACE:
                        user_text = user_text[:-1]
                    else:
                        if event.unicode.isdigit():
                            user_text += event.unicode

        elif current_page == PAGE_RISK_LEVELS and event.key == pygame.K_SPACE:
            current_page = PAGE_MENU

        # Page 2: Menu
        elif current_page == PAGE_MENU:
            if event.type == pygame.MOUSEBUTTONDOWN:
                for rect, text in draw_menu():
                    if rect.collidepoint(event.pos):
                        if text == "Patient details":
                            current_page = PAGE_DETAILS
                        elif text == "History":
                            current_page = PAGE_HISTORY
                        elif text == "Glucose level":
                            current_page = PAGE_GLUCOSE

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                current_page = PAGE_INPUT
                user_text = ""

        # Page 3+: Back navigation
        elif current_page in [PAGE_DETAILS, PAGE_HISTORY, PAGE_GLUCOSE]:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                current_page = PAGE_MENU

    # ---- Drawing ----
    # Draw background first
    if current_page == PAGE_RISK_LEVELS:
        screen.blit(risk_bg, (0, 0))
    else:
        screen.blit(common_bg, (0, 0))

# Then draw page content
    if current_page == PAGE_INPUT:
        color = LIGHT_BLUE if active else GRAY
        pygame.draw.rect(screen, color, input_box, border_radius=5)
        text_surface = font.render(user_text, True, BLACK)
        screen.blit(text_surface, (input_box.x + 10, input_box.y + 10))

        instruction = font.render("Enter Patient ID and press Enter", True, BLACK)
        screen.blit(instruction, (350, 180))

    elif current_page == PAGE_MENU:
        draw_menu(selected_patient_id=patient_id)

    elif current_page == PAGE_DETAILS:
        draw_patient_details(patient_id)

    elif current_page == PAGE_HISTORY:
        draw_history(patient_id)

    elif current_page == PAGE_GLUCOSE:
        draw_glucose_level(patient_id)

    elif current_page == PAGE_RISK_LEVELS:
        draw_risk_levels()


    pygame.display.flip()

pygame.quit()
sys.exit()

        


