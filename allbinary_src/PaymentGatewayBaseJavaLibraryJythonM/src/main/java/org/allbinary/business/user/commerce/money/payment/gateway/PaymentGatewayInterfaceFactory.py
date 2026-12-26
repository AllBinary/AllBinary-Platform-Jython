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
# package org.allbinary.business.user.commerce.money.payment.gateway

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterfaceFactoryInterface import PaymentGatewayInterfaceFactoryInterface


class PaymentGatewayInterfaceFactory(PaymentGatewayInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        PaymentGatewayInterfaceFactory._init_fields(self)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(httpServletRequest="HttpServletRequest")
    def getInstance_j1_1(self, httpServletRequest):
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        commonStrings = CommonStrings.getInstance()
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENT):
                self.logUtil.putF("Getting", self, commonStrings.GET_INSTANCE)
            return (getattr(self, "getInstance_j1_3", self.getInstance) if type(self).__name__ == "PaymentGatewayInterfaceFactory" else self.getInstance)(RequestParams(httpServletRequest).toHashMap())
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENTERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, "getInstance(HttpServletRequest)", e)
            raise e
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(paymentType="BasicPaymentType")
    def getInstance_j1_2(self, paymentType):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(unicode(PaymentGatewayData.NAME), paymentType.getName())
        return (getattr(self, "getInstance_j1_3", self.getInstance) if type(self).__name__ == "PaymentGatewayInterfaceFactory" else self.getInstance)(hashMap)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(hashMap="HashMap")
    def getInstance_j1_3(self, hashMap):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentTypeUtil import BasicPaymentTypeUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        commonStrings = CommonStrings.getInstance()
        try:
            gatewayName = hashMap.get(unicode(PaymentGatewayData.NAME))
            paymentType = BasicPaymentTypeUtil.getInstance().get(gatewayName)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENT):
                self.logUtil.putF("Getting PaymentGatewayInterface for PaymentType: " + (_js if [_js for _js in (paymentType.getName(),)][0] is not None else "null") + " with: " + java_str(hashMap), self, commonStrings.GET_INSTANCE)
            paymentGatewayInterfaceFactoryInterface = paymentType.getPaymentGatewayInterfaceFactoryInterface()
            return paymentGatewayInterfaceFactoryInterface.getInstance(hashMap)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENTERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            raise e

    def getInstance(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[0]).__mro__)):
            return PaymentGatewayInterfaceFactory.__dict__["getInstance_j1_1"].__get__(self, PaymentGatewayInterfaceFactory)(*args)
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "BasicPaymentType" for base in type(args[0]).__mro__)):
            return PaymentGatewayInterfaceFactory.__dict__["getInstance_j1_2"].__get__(self, PaymentGatewayInterfaceFactory)(*args)
        if len(args) == 1:
            return PaymentGatewayInterfaceFactory.__dict__["getInstance_j1_3"].__get__(self, PaymentGatewayInterfaceFactory)(*args)
        implementation = PaymentGatewayInterfaceFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PaymentGatewayInterfaceFactory)(*args)
        return super(PaymentGatewayInterfaceFactory, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.user.commerce.money.payment.types.BasicPaymentType import BasicPaymentType
# from org.allbinary.business.user.commerce.money.payment.types.BasicPaymentTypeUtil import BasicPaymentTypeUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


