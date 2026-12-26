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
# package org.allbinary.business.user.commerce.money.tax.modules

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.business.user.commerce.money.tax.modules.TaxModuleInterface import TaxModuleInterface


class SimpleStateTaxModule(TaxModuleInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "streetAddress" not in vars(self): self.streetAddress = None
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        self.ALL = CommonPhoneStrings.getInstance().STAR
        self.STATETAXPATH = "/generic/taxes/"
        self.STATETAXFILE = "stateTaxation.xml"
        if "document" not in vars(self): self.document = None
    

    def __init__(self):
        SimpleStateTaxModule._init_fields(self)
    

    # throws Exception
    @java_hints(streetAddress="StreetAddress", storeFrontInterface="StoreFrontInterface")
    def getTaxRate(self, streetAddress, storeFrontInterface):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.commerce.money.tax.components.TaxData import TaxData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.streetAddress = streetAddress
        self.storeFrontInterface = storeFrontInterface
        fileAbPath = AbPath((_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (_js if [_js for _js in (FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH,)][0] is not None else "null") + (_js if [_js for _js in (self.storeFrontInterface.getName(),)][0] is not None else "null") + (self.STATETAXPATH if self.STATETAXPATH is not None else "null"), self.STATETAXFILE)
        data = CryptFileReader(TransformInfoObjectConfigData.getInstance().UNCRYPTED_EXTENSION, TransformInfoObjectConfigData.getInstance().ENCRYPTED_EXTENSION).get(fileAbPath)
        self.document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(data)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAX):
            self.logUtil.putF("Tax Doc: " + (_js if [_js for _js in (XmlDocumentHelper.toString(self.document),)][0] is not None else "null"), self, "getTaxRate")
        state = self.streetAddress.getState()
        country = self.streetAddress.getCountry()
        state = state.upper()
        nodeList = self.document.getElementsByTagName(TaxData.NAME)
        for index in range(0, nodeList.getLength()):
            node = nodeList.item(index)
            taxNodeChildren = node.getChildNodes()
            streetAddressNode = DomSearchHelper.getNode(StreetAddressData.NAME, taxNodeChildren)
            taxableStreetAddress = StreetAddress(streetAddressNode)
            stringValidationUtil = StringValidationUtil.getInstance()
            if not (stringValidationUtil.isEmpty(country)) and not (stringValidationUtil.isEmpty(taxableStreetAddress.getCountry())) and java_compare_to(country, taxableStreetAddress.getCountry()) == 0:
                if state is not None and taxableStreetAddress.getState() is not None and java_compare_to(state, taxableStreetAddress.getState()) == 0:
                    rateNode = DomSearchHelper.getNode(TaxData.RATE, taxNodeChildren)
                    taxRate = DomNodeHelper.getTextNodeValue(rateNode)
                    taxRateFloat = float(float(float(taxRate)) * .01)
                    return taxRateFloat
        return float(0)
    

    @java_hints(streetAddress="StreetAddress", storeFrontInterface="StoreFrontInterface")
    def isValid(self, streetAddress, storeFrontInterface):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.commerce.money.tax.components.TaxData import TaxData
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.streetAddress = streetAddress
            self.storeFrontInterface = storeFrontInterface
            fileAbPath = AbPath((_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (_js if [_js for _js in (FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH,)][0] is not None else "null") + (_js if [_js for _js in (self.storeFrontInterface.getName(),)][0] is not None else "null") + (self.STATETAXPATH if self.STATETAXPATH is not None else "null"), self.STATETAXFILE)
            data = CryptFileReader(TransformInfoObjectConfigData.getInstance().UNCRYPTED_EXTENSION, TransformInfoObjectConfigData.getInstance().ENCRYPTED_EXTENSION).get(fileAbPath)
            self.document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(data)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAX):
                self.logUtil.putF("Tax Doc: " + (_js if [_js for _js in (XmlDocumentHelper.toString(self.document),)][0] is not None else "null"), self, self.commonStrings.IS_VALID)
            country = self.streetAddress.getCountry()
            rootNode = self.document.getElementsByTagName(TransformInfoObjectConfigData.getInstance().NAME).item(0)
            nodeList = self.document.getElementsByTagName(TaxData.NAME)
            index = 0
            while index < nodeList.getLength():
                node = nodeList.item(index)
                taxNodeChildren = node.getChildNodes()
                streetAddressNode = DomSearchHelper.getNode(StreetAddressData.NAME, taxNodeChildren)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAX):
                    stringBuffer = StringMaker()
                    stringBuffer.append("StreetAddress Node: ")
                    stringBuffer.append(streetAddressNode.getNodeName())
                    stringBuffer.append(" Value: ")
                    stringBuffer.append(streetAddressNode.getNodeValue())
                    stringBuffer.append(" Number Of Children: ")
                    stringBuffer.appendint(int(streetAddressNode.getChildNodes().getLength()))
                    self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                taxableStreetAddress = StreetAddress(streetAddressNode)
                stringValidationUtil = StringValidationUtil.getInstance()
                if not (stringValidationUtil.isEmpty(country)) and not (stringValidationUtil.isEmpty(taxableStreetAddress.getCountry())) and java_compare_to(taxableStreetAddress.getCountry(), self.ALL) == 0:
                    return True
                if not (stringValidationUtil.isEmpty(country)) and not (stringValidationUtil.isEmpty(taxableStreetAddress.getCountry())) and java_compare_to(country, taxableStreetAddress.getCountry()) == 0:
                    state = self.streetAddress.getState()
                    if state is not None:
                        return True
                index += 1
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to validate", self, self.commonStrings.IS_VALID, e)
            return False
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.address.StreetAddressData import StreetAddressData
# from org.allbinary.business.user.commerce.money.tax.components.TaxData import TaxData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


