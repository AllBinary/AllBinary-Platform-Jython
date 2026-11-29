# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package views.admin.payment.gateway

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpComposite import TransformInfoHttpComposite


@java_inherited_overloads
class PaymentGatewayViewAbstract(TransformInfoHttpComposite):
    def _java_defaults(self):
        vars(self).setdefault("paymentGatewayPrimaryKey", None)

    def _init_fields(self):
        if "paymentGatewayPrimaryKey" not in vars(self): self.paymentGatewayPrimaryKey = None
    

    def __init__(self, transformInfoInterface):
        PaymentGatewayViewAbstract._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(PaymentGatewayViewAbstract, self).__init__(transformInfoInterface)
        PaymentGatewayViewAbstract._init_fields(self)
        self.getFormData(self.getPageContext().getRequest())
    

    def getFormData(self, request):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayPrimaryKey import PaymentGatewayPrimaryKey
        storeName = self.getWeblisketSession().getStoreName()
        gatewayName = request.getParameter(unicode(PaymentGatewayData.NAME))
        self.setPaymentGatewayPrimaryKey(PaymentGatewayPrimaryKey(storeName, gatewayName))
    

    def getPaymentGatewayPrimaryKey(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayPrimaryKey import PaymentGatewayPrimaryKey
        return self.paymentGatewayPrimaryKey
    

    def setPaymentGatewayPrimaryKey(self, paymentGatewayPrimaryKey):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayPrimaryKey import PaymentGatewayPrimaryKey
        self.paymentGatewayPrimaryKey = paymentGatewayPrimaryKey
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayPrimaryKey import PaymentGatewayPrimaryKey
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface


