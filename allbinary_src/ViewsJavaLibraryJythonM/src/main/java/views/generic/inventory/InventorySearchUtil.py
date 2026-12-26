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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InventorySearchUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonPhoneStrings = CommonPhoneStrings.getInstance()
        self.basicItemData = BasicItemData.getInstance()

    def __init__(self):
        InventorySearchUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return InventorySearchUtil.instance
    

    # throws Exception
    @java_hints(searchRequest="SearchRequest")
    def getBasicItemIdColumn(self, searchRequest):
        from ab.views.generic.inventory.InventoryColumnUtil import InventoryColumnUtil
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        inventoryEntityInterface = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
        storeFrontInterface = searchRequest.getStoreFront()
        inventorySearchUtil = InventoryColumnUtil.getInstance()
        column = inventorySearchUtil.getColumnWhereLike(inventoryEntityInterface, storeFrontInterface.getCategoryPath(), self.basicItemData.ID)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF("Number Of Items Found: " + unicode(column.size()), self, "search")
        subStoreVector = storeFrontInterface.getSubStores()
        size = subStoreVector.size()
        for index in range(0, size):
            subStore = subStoreVector.get(index)
            substoreIdColumn = inventorySearchUtil.getColumnWhereLike(inventoryEntityInterface, subStore, self.basicItemData.ID)
            column.addAllList(substoreIdColumn)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF("Number Of Items Found Including SubStores: " + unicode(column.size()), self, "search")
        return column
    

    # throws Exception
    @java_hints(viewDocumentInterface="TransformDocumentInterface", inventoryNode="Node")
    def getNoResults(self, viewDocumentInterface, inventoryNode):
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        inventoryNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(viewDocumentInterface.getDoc(), SearchData.TOTAL_NUMBER_PAGES, self.commonPhoneStrings.ZERO))
        inventoryNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(viewDocumentInterface.getDoc(), SearchData.TOTAL_NUMBER_ITEMS, self.commonPhoneStrings.ZERO))
        success = XmlDocumentHelper.toString(viewDocumentInterface.getDoc())
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF("No Results Xml: " + (success if success is not None else "null"), self, "search")
        return success
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", searchRequest="SearchRequest", column="BasicArrayList")
    def search(self, abeClientInformation, searchRequest, column):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.InventoryData import InventoryData
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemView import BasicItemView
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchParams import SearchParams
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.StoreTransformer import StoreTransformer
        from ab.org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
        from ab.org.allbinary.logic.visual.transform.data.TransformStoreDocumentFactory import TransformStoreDocumentFactory
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpSearch import TransformInfoHttpSearch
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            inventoryEntityInterface = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
            searchParams = searchRequest.getParams()
            startPage = int(searchParams.getStartPageInt())
            endPage = int(searchParams.getEndPageInt())
            pageLength = int(searchParams.getLengthInt())
            savedPagesInRange = 0
            columnValueHashMap = searchParams.get()
            keyword = Replace("-", CommonSeps.getInstance().SPACE).all(columnValueHashMap.get(self.basicItemData.KEYWORDS))
            if StringValidationUtil.getInstance().isEmpty(keyword):
                return None
            stringBuffer = StringMaker()
            if startPage >= 0:
                if pageLength == 0:
                    pageLength = SearchData.DEFAULT_PAGE_LENGTH
                MAXPAGES = 100
                productListingPages = [None] * (MAXPAGES)
                documents = [None] * (MAXPAGES)
                inventoryNodes = [None] * (MAXPAGES)
                keyword = keyword.upper()
                lastPage = -1
                numberOfResultsOnCurrentPage = 0
                numberOfResults = 0
                viewDocumentInterface = TransformStoreDocumentFactory.getInstance(searchRequest)
                inventoryNode = viewDocumentInterface.getDoc().createElement(InventoryData.INVENTORY)
                viewDocumentInterface.getBaseNode().appendChild(inventoryNode)
                inventoryNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(viewDocumentInterface.getDoc(), SearchData.PAGE, unicode(int(startPage))))
                if searchRequest.getFileBaseName() is not None:
                    inventoryNode.appendChild(searchRequest.getFileBaseNameNode(viewDocumentInterface.getDoc()))
                currentPage = -1
                size = column.size()
                for index in range(0, size):
                    product = java_new_string(column.get(index))
                    itemInterface = inventoryEntityInterface.getItem(product)
                    keywords = itemInterface.getKeywords()
                    keywords = keywords.upper()
                    if keywords.find(keyword) != -1:
                        if (_jw if [_jw for _jw in (currentPage + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) >= startPage and (_jw if [_jw for _jw in (currentPage + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) <= endPage:
                            itemNode = BasicItemView(itemInterface, BasicArrayListD()).toXmlNode(viewDocumentInterface.getDoc())
                            itemNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(viewDocumentInterface.getDoc(), BasketData.ITEMTOTALINBASKET, self.commonPhoneStrings.ONE))
                            inventoryNode.appendChild(itemNode.cloneNode(True))
                        currentPage = (_jw if [_jw for _jw in ((java_idiv(((_jw if [_jw for _jw in (numberOfResults + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), pageLength)) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                        numberOfResultsOnCurrentPage = numberOfResultsOnCurrentPage + 1 if numberOfResultsOnCurrentPage != 2147483647 else -2147483648
                        if lastPage < currentPage:
                            if currentPage >= startPage and currentPage <= endPage:
                                inventoryNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(viewDocumentInterface.getDoc(), SearchData.TOTAL_NUMBER_ITEMS_ON_THIS_PAGE, unicode(int(numberOfResultsOnCurrentPage))))
                                documents[currentPage] = viewDocumentInterface.getDoc()
                                inventoryNodes[currentPage] = inventoryNode
                                savedPagesInRange = savedPagesInRange + 1 if savedPagesInRange != 2147483647 else -2147483648
                                viewDocumentInterface = TransformStoreDocumentFactory.getInstance(searchRequest)
                                inventoryNode = viewDocumentInterface.getDoc().createElement(InventoryData.INVENTORY)
                                viewDocumentInterface.getBaseNode().appendChild(inventoryNode)
                                inventoryNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(viewDocumentInterface.getDoc(), SearchData.PAGE, unicode(int((_jw if [_jw for _jw in (currentPage + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))))
                                if searchRequest.getFileBaseName() is not None:
                                    inventoryNode.appendChild(searchRequest.getFileBaseNameNode(viewDocumentInterface.getDoc()))
                            lastPage = currentPage
                            numberOfResultsOnCurrentPage = 0
                        numberOfResults = numberOfResults + 1 if numberOfResults != 2147483647 else -2147483648
                        if lastPage >= (_jw if [_jw for _jw in (MAXPAGES - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                            break
                if numberOfResultsOnCurrentPage > 0 and ((_jw if [_jw for _jw in (currentPage + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) >= startPage and (_jw if [_jw for _jw in (currentPage + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) <= endPage):
                    inventoryNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(viewDocumentInterface.getDoc(), SearchData.TOTAL_NUMBER_ITEMS_ON_THIS_PAGE, unicode(int((_jw if [_jw for _jw in (numberOfResultsOnCurrentPage - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))))
                    documents[lastPage + 1] = viewDocumentInterface.getDoc()
                    inventoryNodes[lastPage + 1] = inventoryNode
                    savedPagesInRange = savedPagesInRange + 1 if savedPagesInRange != 2147483647 else -2147483648
                if numberOfResultsOnCurrentPage > 0:
                    lastPage = lastPage + 1 if lastPage != 2147483647 else -2147483648
                if endPage > (_jw if [_jw for _jw in (MAXPAGES - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                    endPage = (_jw if [_jw for _jw in (MAXPAGES - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                for index in range(startPage, endPage + 1):
                    if index <= lastPage:
                        tempDocument = documents[index]
                        inventoryNodes[index].appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(tempDocument, SearchData.TOTAL_NUMBER_PAGES, unicode(int((_jw if [_jw for _jw in (lastPage + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))))
                        inventoryNodes[index].appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(tempDocument, SearchData.TOTAL_NUMBER_ITEMS, unicode(int(numberOfResults))))
                        for pageIndex in range(0, lastPage + 1):
                            stringBuffer.delete(0, stringBuffer.length())
                            stringBuffer.append(searchRequest.getFileBaseName())
                            if stringBuffer.length() > 0:
                                if pageIndex != 0:
                                    stringBuffer.append(java_str(pageIndex))
                                inventoryNodes[index].appendChild(getattr(ModDomHelper, "createNameValueNodes_j4_1", ModDomHelper.createNameValueNodes)(tempDocument, SearchData.PAGE_INFO, java_str(pageIndex), unicode(stringBuffer)))
                            else:
                                inventoryNodes[index].appendChild(getattr(ModDomHelper, "createNameValueNodes_j4_1", ModDomHelper.createNameValueNodes)(tempDocument, SearchData.PAGE_INFO, java_str(pageIndex), SearchData.SEARCH))
                        success = XmlDocumentHelper.toString(tempDocument)
                        productListingPages[index] = StoreTransformer(abeClientInformation, TransformInfoHttpSearch(searchRequest)).translate(success)
                if savedPagesInRange == 0:
                    result = self.getNoResults(viewDocumentInterface, inventoryNode)
                    productListingPages[0] = StoreTransformer(abeClientInformation, TransformInfoHttpSearch(searchRequest)).translate(result)
                return productListingPages
            else:
                return None
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGINGERROR):
                self.logUtil.put(self.commonStrings.FAILURE, self, "search", e)
            return None
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.InventoryData import InventoryData
# from org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemView import BasicItemView
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.search.SearchData import SearchData
# from org.allbinary.logic.control.search.SearchParams import SearchParams
# from org.allbinary.logic.control.search.SearchRequest import SearchRequest
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.StoreTransformer import StoreTransformer
# from org.allbinary.logic.visual.transform.data.TransformDocumentInterface import TransformDocumentInterface
# from org.allbinary.logic.visual.transform.data.TransformStoreDocumentFactory import TransformStoreDocumentFactory
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpSearch import TransformInfoHttpSearch
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _InventorySearchUtil_instance():
    return InventorySearchUtil()

lazy_static(InventorySearchUtil, "instance", _InventorySearchUtil_instance)

