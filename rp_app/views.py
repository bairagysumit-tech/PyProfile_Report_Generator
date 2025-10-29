from django.shortcuts import render, redirect
from rp_app.models import FraudReport
import os
# Create your views here.

def base(req):
    if req.method == 'POST':
        pass
    else:
        return render(req, 'rp_home.html')
    
    
def AddReport(req):
    if req.method == "POST":
        name = req.POST.get('name')
        fraud = req.POST.get('fraud')
        platform = req.POST.get('platform')
        desc = req.POST.get('desc')
        evidence = req.FILES.get('evidence')
        ext = os.path.splitext(evidence.name)[1].lower()
        if ext not in ['.pdf', '.doc', '.docx', '.jpg', '.jpeg', '.png']:
            evidence = ''
        
        if  fraud != '' and platform != '' and desc != '' and evidence != '':
            fraud_data = FraudReport(reporter_name=name, account_identifier=fraud,platform=platform, description=desc, evidence=evidence)
            fraud_data.save()
            mass="Report Is Submitted."
            tg ='text-gereen-500'
            return render(req, 'rp_addreport.html',{'mass':mass,'tg':tg})
        else:
            mass='Some Thing Wrong....'
            return render(req, 'rp_addreport.html', {'mass':mass})
    else:
        return render(req, 'rp_addreport.html')
    
    
    

def SearchReport(req):
    if req.method == 'POST':
        name = req.POST.get('query')
        req.session['search'] = name
        report = FraudReport.objects.filter(account_identifier=name).order_by('-id')
        report_count = report.count()
        if report_count>0:
            result = report_count
            return render(req,'rp_home.html', {'result':result, 'report':report, 'st':name})
        else:
            mass = "No reports found for this query."
            return render(req,'rp_home.html', {'mass':mass})
    else:
        if 'search' in req.session:
            name = req.session['search']
            report = FraudReport.objects.filter(account_identifier=name).order_by('-id')
            report_count = report.count()
            return render(req,'rp_home.html', {'result':report_count, 'report':report, 'st':name})
        else:
            return render(req,'rp_home.html')
    
    
    
def ReportDitels(req, pk):
    report = FraudReport.objects.get(id = pk)
    file_name = report.evidence.name
    file_ext = os.path.splitext(file_name)[1].lower()
    return render(req, 'rp_ditels.html', {'report':report, 'file_ext':file_ext})



def ReportFilter(req):
    if req.method == 'POST':
        name = req.POST.get('query')
        req.session['search'] = name
        report = FraudReport.objects.filter(account_identifier=name)
        report_count = report.count()
        if report_count>0:
            return redirect('/')
        else:
            mass = "No reports found for this query."
            return render(req,'rp_home.html', {'mass':mass})
    
    else:
        query = req.GET.get('query')
        if query == 'Oldest':
            name = req.session['search']
            report = FraudReport.objects.filter(account_identifier=name)
            result = report.count()
            return render(req, 'rp_home.html',{'report':report, 'result':result,'st':name})
        elif query == 'Latest':
            name = req.session['search']
            report = FraudReport.objects.filter(account_identifier=name).order_by('-id')
            result = report.count()
            return render(req, 'rp_home.html',{'report':report, 'result':result,'st':name})
        elif query == 'Bank':
            name = req.session['search']
            report = FraudReport.objects.filter(account_identifier=name).order_by('-id')
            bank = report.filter(platform = query)
            result = bank.count()
            return render(req, 'rp_home.html',{'report':bank, 'result':result,'st':name})
        elif query == 'Facebook':
            name = req.session['search']
            report = FraudReport.objects.filter(account_identifier=name).order_by('-id')
            bank = report.filter(platform = query)
            result = bank.count()
            return render(req, 'rp_home.html',{'report':bank, 'result':result})
        elif query == 'Instagram':
            name = req.session['search']
            report = FraudReport.objects.filter(account_identifier=name).order_by('-id')
            bank = report.filter(platform = query)
            result = bank.count()
            return render(req, 'rp_home.html',{'report':bank, 'result':result,'st':name})
        elif query == 'Paypal':
            name = req.session['search']
            report = FraudReport.objects.filter(account_identifier=name).order_by('-id')
            bank = report.filter(platform = query)
            result = bank.count()
            return render(req, 'rp_home.html',{'report':bank, 'result':result,'st':name})
        elif query == 'Other':
            name = req.session['search']
            report = FraudReport.objects.filter(account_identifier=name).order_by('-id')
            bank = report.filter(platform = query)
            result = bank.count()
            return render(req, 'rp_home.html',{'report':bank, 'result':result,'st':name})

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    