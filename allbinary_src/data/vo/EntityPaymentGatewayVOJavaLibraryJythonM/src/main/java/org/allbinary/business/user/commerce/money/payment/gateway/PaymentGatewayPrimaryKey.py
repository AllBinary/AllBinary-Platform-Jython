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

# from java.io.Serializable import Serializable


class PaymentGatewayPrimaryKey(object):

    def _init_fields(self):
        if "storeName" not in vars(self): self.storeName = None
        if "name" not in vars(self): self.name = None
    

    def __init__(self, storeName, gatewayName):
        PaymentGatewayPrimaryKey._init_fields(self)
        self.setStoreName(storeName)
        self.setName(gatewayName)
    

    def getStoreName(self):
        return self.storeName
    

    def setStoreName(self, storeName):
        self.storeName = storeName
    

    def getName(self):
        return self.name
    

    def setName(self, name):
        self.name = name
    

    def toString(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFront import StoreFront
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(PaymentGatewayPrimaryKey))
        stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(StoreFront))
        stringBuffer.append(" =")
        stringBuffer.append(self.getStoreName())
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(PaymentGateway))
        stringBuffer.append("=")
        stringBuffer.append(self.getName())
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.business.context.modules.storefront.StoreFront import StoreFront
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


