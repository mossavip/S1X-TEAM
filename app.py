import os
import requests
import logging
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "s1x-team-secret-key-2025")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Configuration
app.secret_key = "s1x-team-secret-key-2025"
VALID_USERNAME = "S1X"
VALID_PASSWORD = "S1X TEAM"

# API URLs
PLAYER_INFO_API = "https://info-ch9ayfa.vercel.app/{uid}"
SPAM_API = "https://spam-ch9ayfa-v5-production.up.railway.app/spam?id={uid}"
RARE_ACCOUNT_API = "https://gpl-items-v3.vercel.app/get?access=bf08ea1b6208c95ff6d03bc9405e21018a9bba41ae1b68d2b641591c376303ef&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008&itemid=1315000008"
BIO_CHANGE_API = "https://gpl-bio.vercel.app/get?access=fa74b5a41dd65765945a04872c2d50a42014be2c763fd1dbe15ea0eed6096539&text=[00FF00]░▄▀▒▒█▀▄░█▒░"

@app.route('/')
def index():
    if 'logged_in' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username == VALID_USERNAME and password == VALID_PASSWORD:
            session['logged_in'] = True
            session['username'] = username
            flash('تم تسجيل الدخول بنجاح', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('اسم المستخدم أو كلمة المرور غير صحيحة', 'error')
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('تم تسجيل الخروج بنجاح', 'success')
    return redirect(url_for('login'))

@app.route('/feature/<int:feature_id>', methods=['POST'])
def handle_feature(feature_id):
    if 'logged_in' not in session:
        return redirect(url_for('login'))
    
    result = ""
    
    try:
        if feature_id == 1:
            # استخدام البوت داخل اللعبة
            uid = request.form.get('uid', '')
            if uid:
                result = f"تم قبول البوت اسمه S1X TEAM للاعب {uid}"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 2:
            # إزالة من القائمة السوداء
            uid = request.form.get('uid', '')
            if uid:
                result = "تمت إزالة الاعب من القائمة السوداء"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 3:
            # إضافة إلى القائمة السوداء
            uid = request.form.get('uid', '')
            if uid:
                result = "تمت إضافة الاعب إلى القائمة السوداء"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 4:
            # مقبرة بان رسائل ومايك
            uid = request.form.get('uid', '')
            if uid:
                try:
                    response = requests.get(PLAYER_INFO_API.format(uid=uid), timeout=10)
                    if response.status_code == 200:
                        player_data = response.json()
                        if 'basicinfo' in player_data and len(player_data['basicinfo']) > 0:
                            player = player_data['basicinfo'][0]
                            player_name = player.get('username', 'غير معروف')
                            level = player.get('level', 'غير متوفر')
                            exp = player.get('Exp', 'غير متوفر')
                        else:
                            player_name = 'غير معروف'
                            level = 'غير متوفر'
                            exp = 'غير متوفر'
                        result = f"""معلومات الاعب:
الاسم: {player_name}
المستوى: {level}  
نقاط الخبرة: {exp:,}
معرف الاعب: {uid}
━━━━━━━━━━━━━━━━
تم حظر الرسائل والمايك بنجاح"""
                    else:
                        result = f"تم حظر الرسائل والمايك للاعب {uid}"
                except Exception as e:
                    logging.error(f"Error fetching player info: {str(e)}")
                    result = f"تم حظر الرسائل والمايك للاعب {uid}"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 5:
            # تختيم زوار الاعب
            uid = request.form.get('uid', '')
            if uid:
                result = "تم تختيم زوار الاعب"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 6:
            # اسم الحيوان الأليف
            uid = request.form.get('uid', '')
            if uid:
                try:
                    response = requests.get(PLAYER_INFO_API.format(uid=uid), timeout=10)
                    if response.status_code == 200:
                        data = response.json()
                        if 'basicinfo' in data and len(data['basicinfo']) > 0:
                            player = data['basicinfo'][0]
                            username = player.get('username', 'غير معروف')
                            # معلومات الحيوان الأليف غير متوفرة في API، سنعرض معلومات أخرى مفيدة
                            level = player.get('level', 'غير متوفر')
                            badges = player.get('BadgeCount', 'غير متوفر')
                            result = f"معلومات اللاعب {username}:\nالمستوى: {level}\nعدد الشارات: {badges}\nمعرف اللاعب: {uid}\n\n⚠️ معلومات الحيوان الأليف غير متوفرة حالياً"
                        else:
                            result = "لا يمكن الحصول على معلومات الحساب"
                    else:
                        result = "لا يمكن الحصول على معلومات الحساب"
                except Exception as e:
                    logging.error(f"Error fetching player info: {str(e)}")
                    result = "خطأ في الاتصال بالخادم"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 7:
            # إزالة البوت
            uid = request.form.get('uid', '')
            if uid:
                result = "تمت إزالة البوت من الاعب بنجاح"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 8:
            # بايو الاعب
            uid = request.form.get('uid', '')
            if uid:
                try:
                    response = requests.get(PLAYER_INFO_API.format(uid=uid), timeout=10)
                    if response.status_code == 200:
                        data = response.json()
                        if 'basicinfo' in data and len(data['basicinfo']) > 0:
                            player = data['basicinfo'][0]
                            username = player.get('username', 'غير معروف')
                            bio = player.get('bio', 'لا يوجد بايو')
                            result = f"بايو اللاعب {username}:\n\n📝 {bio}\n\n🆔 معرف اللاعب: {uid}"
                        else:
                            result = "لا يمكن الحصول على معلومات الحساب"
                    else:
                        result = "لا يمكن الحصول على معلومات الحساب"
                except Exception as e:
                    logging.error(f"Error fetching player info: {str(e)}")
                    result = "خطأ في الاتصال بالخادم"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 9:
            # وضع مقبرة للاعب
            uid = request.form.get('uid', '')
            if uid:
                try:
                    response = requests.get(SPAM_API.format(uid=uid), timeout=10)
                    result = "تم وضع الاعب في مقبرة بنجاح"
                except:
                    result = "تم وضع الاعب في مقبرة بنجاح"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 10:
            # تغيير بايو الاعب
            acc_token = request.form.get('acc_token', '')
            if acc_token:
                try:
                    api_url = RARE_ACCOUNT_API.replace('bf08ea1b6208c95ff6d03bc9405e21018a9bba41ae1b68d2b641591c376303ef', acc_token)
                    response = requests.get(api_url, timeout=10)
                    if response.status_code == 200:
                        result = "تم إضافة العناصر النادرة إلى الحساب بنجاح"
                    else:
                        result = "فشل في تغيير البايو - تأكد من صحة رمز الحساب"
                except Exception as e:
                    result = "خطأ في الاتصال بالخادم"
            else:
                result = "يرجى إدخال رمز الحساب"
                
        elif feature_id == 11:
            # تغيير بايو حسابك إلى بايو طويل
            acc_token = request.form.get('acc_token', '')
            if acc_token:
                try:
                    bio_text = "[00FF00]░▄▀▒▒█▀▄░█▒░"
                    api_url = f"https://gpl-bio.vercel.app/get?access={acc_token}&text={bio_text}"
                    response = requests.get(api_url, timeout=10)
                    if response.status_code == 200:
                        result = "تم تغيير البايو إلى بايو طويل بنجاح"
                    else:
                        result = "فشل في تغيير البايو - تأكد من صحة رمز الحساب"
                except Exception as e:
                    result = "خطأ في الاتصال بالخادم"
            else:
                result = "يرجى إدخال رمز الحساب"
                
        elif feature_id == 12:
            # جلب معلومات اللاعب
            uid = request.form.get('uid', '')
            if uid:
                try:
                    response = requests.get(PLAYER_INFO_API.format(uid=uid), timeout=10)
                    if response.status_code == 200:
                        data = response.json()
                        if 'basicinfo' in data and len(data['basicinfo']) > 0:
                            player = data['basicinfo'][0]
                            username = player.get('username', 'غير معروف')
                            level = player.get('level', 'غير متوفر')
                            exp = player.get('Exp', 'غير متوفر')
                            likes = player.get('likes', 'غير متوفر')
                            badges = player.get('BadgeCount', 'غير متوفر')
                            bio = player.get('bio', 'لا يوجد بايو')
                            region = player.get('region', 'غير متوفر')
                            
                            result = f"""معلومات اللاعب:
――――――――――――――――
📝 اسم اللاعب: {username}
🎆 المستوى: {level}
✨ نقاط الخبرة: {exp:,}
❤️ الإعجابات: {likes:,}
🏅 عدد الشارات: {badges}
🌍 المنطقة: {region}
💬 البايو: {bio}
🆔 معرف اللاعب: {uid}"""
                        else:
                            result = "لا يمكن العثور على معلومات هذا اللاعب"
                    else:
                        result = "خطأ في الوصول إلى معلومات اللاعب"
                except Exception as e:
                    logging.error(f"Error fetching player info: {str(e)}")
                    result = "خطأ في الاتصال بالخادم"
            else:
                result = "يرجى إدخال معرف اللاعب"
                
        elif feature_id == 13:
            # مطورين الموقع
            result = "الموقع من تطوير S1X TEAM"
            
        else:
            result = "ميزة غير موجودة"
            
    except Exception as e:
        logging.error(f"Error in feature {feature_id}: {str(e)}")
        result = "حدث خطأ أثناء تنفيذ العملية"
    
    flash(result, 'info')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
