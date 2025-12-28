import os
import re
import uuid
import tempfile
from flask import Flask, request, render_template, send_file, abort
from model import RegForm
from flask_bootstrap import Bootstrap
import openpyxl
import qrcode
from openpyxl.drawing.image import Image

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', os.urandom(16))
Bootstrap(app)


def is_valid_store_name(name: str) -> bool:
    """驗證店名是否合法（只允許中英文、數字、底線）"""
    return bool(re.match(r'^[\w\u4e00-\u9fff\s\-]+$', name)) and len(name) <= 50


@app.route('/', methods=['GET', 'POST'])
def registration():
    form = RegForm()
    if request.method == 'POST' and form.validate_on_submit():
        store_name = form.store_name.data.strip()
        
        # 驗證店名，防止路徑遍歷攻擊
        if not is_valid_store_name(store_name):
            abort(400, '店名包含非法字元')
        
        # 使用暫存目錄避免檔案競爭條件
        with tempfile.TemporaryDirectory() as tmpdir:
            xfile = openpyxl.load_workbook('result.xlsx')
            sheet = xfile.active
            sheet.title = store_name
            sheet['C1'] = store_name

            equipment_data = [
                (form.equipment_number_one, form.equipment_code_one, form.equipment_time_one, form.equipment_money_one, 'E3', 3),
                (form.equipment_number_two, form.equipment_code_two, form.equipment_time_two, form.equipment_money_two, 'E4', 4),
                (form.equipment_number_three, form.equipment_code_three, form.equipment_time_three, form.equipment_money_three, 'E5', 5),
                (form.equipment_number_four, form.equipment_code_four, form.equipment_time_four, form.equipment_money_four, 'E6', 6),
            ]

            for i, (num, code, time, money, img_cell, row) in enumerate(equipment_data):
                if code.data:
                    # 使用 UUID 避免檔案名稱衝突
                    img_path = os.path.join(tmpdir, f'{uuid.uuid4()}.png')
                    img_qr = qrcode.make(code.data)
                    img_qr.save(img_path)
                    
                    img = Image(img_path)
                    img.height = 140
                    img.width = 140
                    sheet.add_image(img, img_cell)
                
                sheet[f'A{row}'] = num.data
                sheet[f'B{row}'] = code.data
                sheet[f'C{row}'] = time.data
                sheet[f'D{row}'] = money.data

            # 輸出檔案到暫存目錄
            output_path = os.path.join(tmpdir, f'{store_name}.xlsx')
            xfile.save(output_path)

            return send_file(
                output_path,
                as_attachment=True,
                download_name=f'{store_name}.xlsx'
            )

    return render_template('registration.html', form=form)


if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    app.run(debug=debug_mode)
