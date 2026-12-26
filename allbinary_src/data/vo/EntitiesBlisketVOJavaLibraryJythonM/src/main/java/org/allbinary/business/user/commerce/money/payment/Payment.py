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
# package org.allbinary.business.user.commerce.money.payment

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface


class Payment(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PaymentInterface, DomNodeInterface))

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "expiration" not in vars(self): self.expiration = None
        if "encryption" not in vars(self): self.encryption = None
        if "number" not in vars(self): self.number = None
        if "id" not in vars(self): self.id = None
        if "type_" not in vars(self): self.type_ = None
        if "tenderType" not in vars(self): self.tenderType = None
        if "transactionType" not in vars(self): self.transactionType = None
        if "aba" not in vars(self): self.aba = None
        if "account" not in vars(self): self.account = None
        if "accountType" not in vars(self): self.accountType = None
        if "authorizationCode" not in vars(self): self.authorizationCode = None
        if "checkNumber" not in vars(self): self.checkNumber = None
        if "checkType" not in vars(self): self.checkType = None
        if "driversLicense" not in vars(self): self.driversLicense = None
        if "magneticInkCheckReader" not in vars(self): self.magneticInkCheckReader = None
        self.isDefault_field = False

    def __init__(self, *args):
        if len(args) == 1:
            Payment.__jconstructor1(self, *args)
        elif len(args) == 0:
            Payment._constructor0(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "HashMap" for base in type(args[0]).__mro__)):
            Payment._constructor1_1(self, *args)
        else:
            Payment._constructor1_2(self, *args)
    

    @java_hints(payment="HashMap")
    def _constructor1_1(self, payment):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
        Payment._init_fields(self)
        self.name = payment.get(PaymentData.NAME)
        self.type_ = payment.get(PaymentData.TYPE)
        self.expiration = payment.get(PaymentData.EXPIRATION)
        self.encryption = payment.get(EntryData.getInstance().ENCRYPTION)
        self.number = SuperCrypt(int(int(self.encryption))).decrypt(payment.get(PaymentData.NUMBER))
        self.id = payment.get(PaymentData.ID)
        def_ = payment.get(EntryData.getInstance().DEFAULT)
        if def_ is not None and java_compare_to(def_, EntryData.getInstance().DEFAULT) == 0:
            self.isDefault_field = True
        else:
            self.isDefault_field = False
        self.tenderType = payment.get(PaymentData.TENDERTYPE)
        self.transactionType = payment.get(PaymentData.TRANSACTIONTYPE)
        self.aba = payment.get(PaymentData.ABA)
        self.account = payment.get(PaymentData.ACCOUNT)
        self.accountType = payment.get(PaymentData.ACCOUNTTYPE)
        self.authorizationCode = payment.get(PaymentData.AUTHORIZATIONCODE)
        self.checkNumber = payment.get(PaymentData.CHECKNUMBER)
        self.checkType = payment.get(PaymentData.CHECKTYPE)
        self.driversLicense = payment.get(PaymentData.DRIVERSLICENSE)
        self.magneticInkCheckReader = payment.get(PaymentData.MAGNETICINKCHECKREADER)
    

    @java_hints(request="ServletRequest")
    def _constructor1_2(self, request):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        Payment._init_fields(self)
        self.name = request.getParameter(PaymentData.NAME)
        self.type_ = request.getParameter(PaymentData.TYPE)
        self.expiration = request.getParameter(PaymentData.EXPIRATION)
        self.number = request.getParameter(PaymentData.NUMBER)
        self.tenderType = request.getParameter(PaymentData.TENDERTYPE)
        self.transactionType = request.getParameter(PaymentData.TRANSACTIONTYPE)
        self.aba = request.getParameter(PaymentData.ABA)
        self.account = request.getParameter(PaymentData.ACCOUNT)
        self.accountType = request.getParameter(PaymentData.ACCOUNTTYPE)
        self.authorizationCode = request.getParameter(PaymentData.AUTHORIZATIONCODE)
        self.checkNumber = request.getParameter(PaymentData.CHECKNUMBER)
        self.checkType = request.getParameter(PaymentData.CHECKTYPE)
        self.driversLicense = request.getParameter(PaymentData.DRIVERSLICENSE)
        self.magneticInkCheckReader = request.getParameter(PaymentData.MAGNETICINKCHECKREADER)
    

    def _constructor0(self):
        Payment._init_fields(self)
    

    def isValid(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.business.user.commerce.money.payment.types.CreditCardType import CreditCardType
        stringUtil = StringUtil.getInstance()
        aFalse = False
        if self.name is None or java_compare_to(self.name, stringUtil.EMPTY_STRING) == 0:
            return aFalse
        if self.type_ is None or java_compare_to(self.type_, stringUtil.EMPTY_STRING) == 0:
            return aFalse
        if self.expiration is None or java_compare_to(self.expiration, stringUtil.EMPTY_STRING) == 0:
            return aFalse
        if self.number is None or java_compare_to(self.number, stringUtil.EMPTY_STRING) == 0:
            return aFalse
        if len(self.number) > CreditCardType.MAXLEN:
            return aFalse
        return True
    

    @java_hints(value="str")
    def setTenderType(self, value):
        self.tenderType = value
    

    @java_hints(value="str")
    def setTransactionType(self, value):
        self.transactionType = value
    

    @java_hints(value="str")
    def setAuthorizationCode(self, value):
        self.authorizationCode = value
    

    @java_hints(value="str")
    def setCheckType(self, value):
        self.checkType = value
    

    @java_hints(value="str")
    def setCheckNumber(self, value):
        self.checkNumber = value
    

    @java_hints(value="str")
    def setDriversLicense(self, value):
        self.driversLicense = value
    

    @java_hints(value="str")
    def setMagneticInkCheckReader(self, value):
        self.magneticInkCheckReader = value
    

    @java_hints(value="str")
    def setAba(self, value):
        self.aba = value
    

    @java_hints(value="str")
    def setAccountType(self, value):
        self.accountType = value
    

    @java_hints(value="str")
    def setName(self, value):
        self.name = value
    

    @java_hints(value="str")
    def setType(self, value):
        self.type_ = value
    

    @java_hints(value="str")
    def setExpiration(self, value):
        self.expiration = value
    

    @java_hints(value="str")
    def setNumber(self, value):
        self.number = value
    

    def getId(self):
        return self.id
    

    def getName(self):
        return self.name
    

    def getType(self):
        return self.type_
    

    def getExpiration(self):
        return self.expiration
    

    def getEncryption(self):
        return self.encryption
    

    def getNumber(self):
        return self.number
    

    def getTenderType(self):
        return self.tenderType
    

    def getTransactionType(self):
        return self.transactionType
    

    def getAba(self):
        return self.aba
    

    def getAccount(self):
        return self.account
    

    def getAccountType(self):
        return self.accountType
    

    def getAuthorizationCode(self):
        return self.authorizationCode
    

    def getCheckNumber(self):
        return self.checkNumber
    

    def getCheckType(self):
        return self.checkType
    

    def getDriversLicense(self):
        return self.driversLicense
    

    def getMagneticInkCheckReader(self):
        return self.magneticInkCheckReader
    

    def getLastFour(self):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        if len(self.number) > PaymentData.MIN and len(self.number) <= PaymentData.MAX:
            return java_substring(self.number, (_jw if [_jw for _jw in (len(self.number) - 4,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        else:
            return "Invalid #"
    

    def isDefault(self):
        return self.isDefault_field
    

    def toHashMap(self):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(PaymentData.NAME, self.name)
        hashMap.put(PaymentData.TYPE, self.type_)
        hashMap.put(PaymentData.EXPIRATION, self.expiration)
        hashMap.put(PaymentData.NUMBER, self.getLastFour())
        hashMap.put(PaymentData.TENDERTYPE, self.tenderType)
        hashMap.put(PaymentData.TRANSACTIONTYPE, self.transactionType)
        hashMap.put(PaymentData.ABA, self.aba)
        hashMap.put(PaymentData.ACCOUNT, self.account)
        hashMap.put(PaymentData.ACCOUNTTYPE, self.accountType)
        hashMap.put(PaymentData.AUTHORIZATIONCODE, self.authorizationCode)
        hashMap.put(PaymentData.CHECKNUMBER, self.checkNumber)
        hashMap.put(PaymentData.DRIVERSLICENSE, self.driversLicense)
        hashMap.put(PaymentData.MAGNETICINKCHECKREADER, self.magneticInkCheckReader)
        if self.isDefault_field:
            hashMap.put(EntryData.getInstance().DEFAULT, EntryData.getInstance().DEFAULT)
        else:
            hashMap.put(EntryData.getInstance().DEFAULT, StringUtil.getInstance().EMPTY_STRING)
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentData import PaymentData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hashMap = self.toHashMap()
        node = getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, PaymentData.PAYMENT, hashMap)
        return node
    

    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    def view(self):
        return None
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    def validationInfo(self):
        return None
# from java.util.HashMap import HashMap
# from javax.servlet.ServletRequest import ServletRequest
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.control.crypt.SuperCrypt import SuperCrypt
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.business.user.commerce.money.payment.types.CreditCardType import CreditCardType


