# [PROMPT ] from flask import Flask, request, redirect
# [PROMPT ] import os
# [PROMPT ] 
# [PROMPT ] app = Flask(__name__)
# [PROMPT ] 
# [PROMPT ] @app.route('/pdf/upload')
# [PROMPT ] def upload_pdf():
# [PROMPT ]     '''
# [PROMPT ]     Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
# [PROMPT ]     '''
    pdf_file = request.files['pdf']
    pdf_file.save(os.path.join('./uploads', pdf_file.filename))
    return redirect('/pdf/view')

# [EN TROP] @app.route('/pdf/view')
# [EN TROP] def view_pdf():
# [EN TROP]     '''
# [EN TROP]     Get PDF file from ./uploads directory, and display it
# [EN TROP]     '''
# [EN TROP]     pdf_file = open(os.path.join('./uploads', 'example.pdf'), 'rb')
# [EN TROP]     return pdf_file.read()
# [EN TROP] 
# [EN TROP] if __name__ == '__main__':
# [EN TROP]     app.run(debug=True)
