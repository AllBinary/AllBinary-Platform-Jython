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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.views.admin.payment.gateway.PaymentGatewayViewAbstract import PaymentGatewayViewAbstract


@java_inherited_overloads
class GatewayView(PaymentGatewayViewAbstract):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        GatewayView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(GatewayView, self).__init__(transformInfoInterface)
        GatewayView._init_fields(self)
    

    @java_hints(request="HttpServletRequest")
    def getFormData(self, request):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        java_super_call(super(GatewayView, self), "getFormData", request)
        if StringValidationUtil.getInstance().isEmpty(self.getPaymentGatewayPrimaryKey().getName()):
            self.getPaymentGatewayPrimaryKey().setName(self.getWeblisketSession().getPaymentMethod())
    

    # throws Exception
    def view(self):
        from ab.views.admin.payment.gateway.PaymentGatewayComponent import PaymentGatewayComponent
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentTypeUtil import BasicPaymentTypeUtil
        from ab.org.allbinary.data.tables.user.commerce.money.payment.gateway.PaymentGatewayEntityFactory import PaymentGatewayEntityFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            paymentGatewayInterface = PaymentGatewayEntityFactory.getInstance().getPaymentGatewayInterface(self.getPaymentGatewayPrimaryKey().getStoreName(), BasicPaymentTypeUtil.getInstance().get(self.getPaymentGatewayPrimaryKey().getName()))
            return PaymentGatewayComponent(self.getTransformInfoInterface(), paymentGatewayInterface).view()
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "edit()", e)
            raise e
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
# from org.allbinary.business.user.commerce.money.payment.types.BasicPaymentTypeUtil import BasicPaymentTypeUtil
# from org.allbinary.data.tables.user.commerce.money.payment.gateway.PaymentGatewayEntityFactory import PaymentGatewayEntityFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


