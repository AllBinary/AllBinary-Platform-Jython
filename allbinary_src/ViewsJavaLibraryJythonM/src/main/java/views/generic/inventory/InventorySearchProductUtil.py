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
# package views.generic.inventory

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InventorySearchProductUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.ITEM_NOT_FOUND = "Item Not Found."

    def __init__(self):
        InventorySearchProductUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return InventorySearchProductUtil.instance
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", searchRequest="SearchRequest", product="str")
    def getProduct(self, abeClientInformation, searchRequest, product):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemView import BasicItemView
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.StoreTransformer import StoreTransformer
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        from ab.org.allbinary.logic.visual.transform.data.TransformStoreDocumentFactory import TransformStoreDocumentFactory
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpSearch import TransformInfoHttpSearch
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            inventoryEntityInterface = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
            itemInterface = inventoryEntityInterface.getItem(product)
            if itemInterface is not None:
                viewDocumentInterface = TransformStoreDocumentFactory.getInstance(searchRequest)
                viewDocumentInterface.getBaseNode().appendChild(BasicItemView(itemInterface, BasicArrayListD()).toXmlNode(viewDocumentInterface.getDoc()))
                success = XmlDocumentHelper.toString(viewDocumentInterface.getDoc())
                outputStr = StoreTransformer(abeClientInformation, TransformInfoHttpSearch(searchRequest)).translate(success)
                return outputStr
            else:
                return self.ITEM_NOT_FOUND
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGINGERROR):
                self.logUtil.put(self.commonStrings.FAILURE, self, "getProduct", e)
            raise Exception("Failed to getProduct")
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.commerce.inventory.item.BasicItemView import BasicItemView
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.search.SearchRequest import SearchRequest
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.StoreTransformer import StoreTransformer
# from org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
# from org.allbinary.logic.visual.transform.data.TransformStoreDocumentFactory import TransformStoreDocumentFactory
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpSearch import TransformInfoHttpSearch
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _InventorySearchProductUtil_instance():
    return InventorySearchProductUtil()

lazy_static(InventorySearchProductUtil, "instance", _InventorySearchProductUtil_instance)

