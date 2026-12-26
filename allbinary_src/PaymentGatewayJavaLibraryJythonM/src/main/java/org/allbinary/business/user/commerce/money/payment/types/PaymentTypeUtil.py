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
from ab.java.lang.JavaRuntimeStatic import java_static_block
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PaymentTypeUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "PAYMENTGATEWAYFILEPATHSTRING" not in vars(self): self.PAYMENTGATEWAYFILEPATHSTRING = None
        self.SHIPPINGMETHODSFILENAME = "paymentGatewayTypes.xml"
        self.defaultName = None
        self.paymentTypeVector = BasicArrayListD()
    

    @staticmethod
    def _static_init():
        pass
    

    @staticmethod
    def getInstance():
        return PaymentTypeUtil.instance
    

    def __init__(self):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        PaymentTypeUtil._init_fields(self)
        stringBuffer = StringMaker()
        sep = AbPathData.getInstance().SEPARATOR
        stringBuffer.append(sep)
        stringBuffer.append("generic")
        stringBuffer.append(sep)
        stringBuffer.append("user")
        stringBuffer.append(sep)
        stringBuffer.append("commerce")
        stringBuffer.append(sep)
        stringBuffer.append("money")
        stringBuffer.append(sep)
        stringBuffer.append("payment")
        stringBuffer.append(sep)
        stringBuffer.append("gateway")
        stringBuffer.append(sep)
        self.PAYMENTGATEWAYFILEPATHSTRING = unicode(stringBuffer)
    

    @java_hints(paymentType="PaymentType")
    def add(self, paymentType):
        self.paymentTypeVector.add(paymentType)
    

    # throws Exception
    @java_hints(paymentTypeString="str")
    def get(self, paymentTypeString):
        size = self.paymentTypeVector.size()
        for i in range(0, size):
            paymentType = self.paymentTypeVector.get(i)
            if java_compare_to(paymentType.getBasicPaymentType().getName(), paymentTypeString) == 0:
                return paymentType
        raise Exception("Unknown PaymentType: " + (paymentTypeString if paymentTypeString is not None else "null"))
    

    # throws Exception
    @java_hints(storeName="str")
    def initDefault(self, storeName):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewaysData import PaymentGatewaysData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENT):
            self.logUtil.putF("initDefault Payment: " + (self.defaultName if self.defaultName is not None else "null"), self, "initDefault")
        if StringValidationUtil.getInstance().isEmpty(self.defaultName):
            stringBuffer = StringMaker()
            stringBuffer.append(URLGLOBALS.getMainPath())
            stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH)
            stringBuffer.append(storeName)
            stringBuffer.append(AbPathData.getInstance().SEPARATOR)
            stringBuffer.append(self.PAYMENTGATEWAYFILEPATHSTRING)
            abPath = AbPath(unicode(stringBuffer), self.SHIPPINGMETHODSFILENAME)
            data = CryptFileReader(TransformInfoObjectConfigData.getInstance().UNCRYPTED_EXTENSION, TransformInfoObjectConfigData.getInstance().ENCRYPTED_EXTENSION).get(abPath)
            document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(data)
            nodeList = document.getElementsByTagName(PaymentGatewaysData.NAME)
            index = 0
            while index < nodeList.getLength():
                node = nodeList.item(index)
                defaultPaymentGatewayNode = DomSearchHelper.getNode(EntryData.getInstance().DEFAULT, node.getChildNodes())
                defaultPaymentGatewayNodeValue = DomNodeHelper.getTextNodeValue(defaultPaymentGatewayNode)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENT):
                    self.logUtil.putF("DefaultPaymentGatewayNodeValue: " + (defaultPaymentGatewayNodeValue if defaultPaymentGatewayNodeValue is not None else "null"), self, "initDefault")
                if not (StringValidationUtil.getInstance().isEmpty(defaultPaymentGatewayNodeValue)):
                    self.defaultName = defaultPaymentGatewayNodeValue
                index += 1
    

    # throws Exception
    @java_hints(storeName="str")
    def getDefault(self, storeName):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PAYMENT):
            self.logUtil.putF(self.commonStrings.START, self, "getDefault")
        self.initDefault(storeName)
        if not (StringValidationUtil.getInstance().isEmpty(self.defaultName)):
            return self.get(self.defaultName)
        raise Exception("No Default: " + (self.defaultName if self.defaultName is not None else "null"))
    

    @java_hints(paymentType="PaymentType")
    def isContain(self, paymentType):
        return self.paymentTypeVector.contains(paymentType)
    

    @java_hints(a_PaymentTypeVector="BasicArrayList")
    def difference(self, a_PaymentTypeVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        diff = BasicArrayListD()
        size = self.paymentTypeVector.size()
        for i in range(0, size):
            paymentType = self.paymentTypeVector.get(i)
            if not (a_PaymentTypeVector.contains(paymentType)):
                diff.add(paymentType)
        return diff
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewaysData import PaymentGatewaysData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _PaymentTypeUtil_instance():
    return PaymentTypeUtil()

lazy_static(PaymentTypeUtil, "instance", _PaymentTypeUtil_instance)

java_static_block(PaymentTypeUtil)

