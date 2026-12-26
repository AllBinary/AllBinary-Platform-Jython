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
# package org.allbinary.business.user.commerce.money.tax

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TaxFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.TAXATIONFILENAME = "taxationMethod.xml"
    

    @staticmethod
    def getInstance_j0():
        return TaxFactory.instance
    

    def __init__(self):
        TaxFactory._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", storeFrontInterface="StoreFrontInterface")
    def getInstance_j2(self, abeClientInformation, storeFrontInterface):
        from ab.org.allbinary.business.DynamicObjectData import DynamicObjectData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.money.tax.components.TaxData import TaxData
        from ab.org.allbinary.business.user.commerce.money.tax.modules.SimpleStateTaxModule import SimpleStateTaxModule
        from ab.org.allbinary.business.user.commerce.money.tax.modules.TaxModuleInterface import TaxModuleInterface
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.loader.AbeFactory import AbeFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getMainPath())
        stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH)
        stringBuffer.append(storeFrontInterface.getName())
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        stringBuffer.append("generic")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        stringBuffer.append("taxes")
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        abPath = AbPath(unicode(stringBuffer), self.TAXATIONFILENAME)
        transformInfoObjectConfigData = TransformInfoObjectConfigData.getInstance()
        data = CryptFileReader(transformInfoObjectConfigData.UNCRYPTED_EXTENSION, transformInfoObjectConfigData.ENCRYPTED_EXTENSION).get(abPath)
        document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(data)
        taxNameNodeList = document.getElementsByTagName(TaxData.NAME)
        index = 0
        while index < taxNameNodeList.getLength():
            node = taxNameNodeList.item(index)
            nodeList = node.getChildNodes()
            if nodeList is not None:
                classNameNode = DomSearchHelper.getNode(DynamicObjectData.NAME, nodeList)
                if classNameNode is not None:
                    className = DomNodeHelper.getTextNodeValue(classNameNode)
                    return AbeFactory.getInstance().getInstance(abeClientInformation, className)
                else:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAX):
                        self.logUtil.putF("Class Node Null", self, self.commonStrings.GET_INSTANCE)
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAX):
                    self.logUtil.putF("Tax Name Node Node Children", self, self.commonStrings.GET_INSTANCE)
            index += 1
        return SimpleStateTaxModule()

    def getInstance(self=None, *args):
        if self is None and not args: return TaxFactory.getInstance_j0()
        implementation = TaxFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TaxFactory)(*args)
        return super(TaxFactory, self).getInstance(*args)
# from org.allbinary.business.DynamicObjectData import DynamicObjectData
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.money.tax.components.TaxData import TaxData
# from org.allbinary.business.user.commerce.money.tax.modules.SimpleStateTaxModule import SimpleStateTaxModule
# from org.allbinary.business.user.commerce.money.tax.modules.TaxModuleInterface import TaxModuleInterface
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.loader.AbeFactory import AbeFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigData import TransformInfoObjectConfigData
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _TaxFactory_instance():
    return TaxFactory()

lazy_static(TaxFactory, "instance", _TaxFactory_instance)

