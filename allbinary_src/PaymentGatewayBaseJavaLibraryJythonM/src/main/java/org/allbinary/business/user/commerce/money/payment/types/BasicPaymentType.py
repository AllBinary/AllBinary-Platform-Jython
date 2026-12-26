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
# package org.allbinary.business.user.commerce.money.payment.types

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class BasicPaymentType(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "value" not in vars(self): self.value = None
        if "paymentGatewayInterfaceFactoryInterface" not in vars(self): self.paymentGatewayInterfaceFactoryInterface = None
        if "paymentGatewayDomNodeFactoryInterface" not in vars(self): self.paymentGatewayDomNodeFactoryInterface = None

    def __init__(self, *args):
        if len(args) == 1:
            BasicPaymentType._constructor1(self, *args)
        elif len(args) == 3:
            BasicPaymentType._constructor3(self, *args)
    

    @java_hints(paymentMethod="str")
    def _constructor1(self, paymentMethod):
        BasicPaymentType._init_fields(self)
        self.init(paymentMethod)
    

    @java_hints(paymentMethod="str", paymentGatewayInterfaceFactoryInterface="PaymentGatewayInterfaceFactoryInterface", paymentGatewayDomNodeFactoryInterface="PaymentGatewayDomNodeFactoryInterface")
    def _constructor3(self, paymentMethod, paymentGatewayInterfaceFactoryInterface, paymentGatewayDomNodeFactoryInterface):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterfaceFactoryInterface import PaymentGatewayInterfaceFactoryInterface
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.modules.gateway.PaymentGatewayDomNodeFactoryInterface import PaymentGatewayDomNodeFactoryInterface
        BasicPaymentType._init_fields(self)
        self.init(paymentMethod)
        self.paymentGatewayInterfaceFactoryInterface = paymentGatewayInterfaceFactoryInterface
        self.paymentGatewayDomNodeFactoryInterface = paymentGatewayDomNodeFactoryInterface
    

    @java_hints(paymentMethod="str")
    def init(self, paymentMethod):
        from ab.org.allbinary.business.user.commerce.money.payment.types.BasicPaymentTypeUtil import BasicPaymentTypeUtil
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        hashMap = StdUtil.getInstance().createHashMap()
        UNDERSCORE = "_"
        hashMap.put(CommonSeps.getInstance().SPACE, UNDERSCORE)
        hashMap.put(AbPathData.getInstance().EXTENSION_SEP, UNDERSCORE)
        hashMap.put("-", UNDERSCORE)
        replace = Replace(hashMap)
        self.name = replace.all(paymentMethod)
        self.value = paymentMethod
        BasicPaymentTypeUtil.getInstance().add(self)
    

    def getName(self):
        return self.name
    

    def getValue(self):
        return self.value
    

    # throws Exception
    def getPaymentGatewayInterfaceFactoryInterface(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterfaceFactoryInterface import PaymentGatewayInterfaceFactoryInterface
        if self.paymentGatewayInterfaceFactoryInterface is None:
            raise Exception("PaymentGatewayInterfaceFactoryInterface is Null")
        return self.paymentGatewayInterfaceFactoryInterface
    

    # throws Exception
    def getPaymentGatewayDomNodeFactoryInterface(self):
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.modules.gateway.PaymentGatewayDomNodeFactoryInterface import PaymentGatewayDomNodeFactoryInterface
        if self.paymentGatewayDomNodeFactoryInterface is None:
            raise Exception("PaymentGatewayDomNodeFactoryInterface is Null")
        return self.paymentGatewayDomNodeFactoryInterface
    

    def getKey(self):
        return self.getName()
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        vector = BasicArrayListD()
        vector.add(self.name)
        vector.add(self.value)
        return vector
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(unicode(PaymentGatewayData.NAME), self.name)
        hashMap.put(unicode(PaymentGatewayData.VALUE), self.value)
        return hashMap
    

    def toString(self):
        return self.name

    def __str__(self):
        return self.toString()
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayData import PaymentGatewayData
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterfaceFactoryInterface import PaymentGatewayInterfaceFactoryInterface
# from org.allbinary.business.user.commerce.money.payment.gateway.modules.gateway.PaymentGatewayDomNodeFactoryInterface import PaymentGatewayDomNodeFactoryInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.string.CommonSeps import CommonSeps


