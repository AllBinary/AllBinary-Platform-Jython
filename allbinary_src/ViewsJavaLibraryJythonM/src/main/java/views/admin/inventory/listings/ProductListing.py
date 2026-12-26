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
# package views.admin.inventory.listings

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.views.admin.inventory.listings.ProductListingInterface import ProductListingInterface


class ProductListing(ProductListingInterface):

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        self.logUtil = LogUtil.getInstance()
        self.directory = Directory.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "storeFronts" not in vars(self): self.storeFronts = None
        if "staticPages" not in vars(self): self.staticPages = None
        if "inventory" not in vars(self): self.inventory = None
        if "searchRequest" not in vars(self): self.searchRequest = None
        self.INVENTORY = ".InventoryView"
    

    @java_hints(searchRequest="SearchRequest")
    def __init__(self, searchRequest):
        from ab.org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntity import StoreFrontsEntity
        from ab.org.allbinary.data.tables.staticpages.StaticPagesEntity import StaticPagesEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        ProductListing._init_fields(self)
        self.searchRequest = searchRequest
        self.storeFronts = StoreFrontsEntity()
        self.staticPages = StaticPagesEntity()
        self.inventory = InventoryEntity()
    

    # throws Exception
    @java_hints(storeFront="StoreFrontInterface")
    def getHashSet(self, storeFront):
        from ab.java.util.HashSet import HashSet
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.tokens.UniqueTokens import UniqueTokens
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.views.generic.inventory.InventoryColumnUtil import InventoryColumnUtil
        inventoryColumnUtil = InventoryColumnUtil.getInstance()
        keywords = inventoryColumnUtil.getColumnWhereLike(self.inventory, storeFront.getCategoryPath(), self.basicItemData.KEYWORDS)
        subStoreVector = storeFront.getSubStores()
        size = subStoreVector.size()
        for index in range(0, size):
            subStore = subStoreVector.get(index)
            substoreKeywords = inventoryColumnUtil.getColumnWhereLike(self.inventory, (_js if [_js for _js in (AbPathData.getInstance().SEPARATOR,)][0] is not None else "null") + (subStore if subStore is not None else "null"), self.basicItemData.CATEGORY)
            keywords.addAllList(substoreKeywords)
        uniqueTokens = UniqueTokens()
        keywordHashSet = uniqueTokens.getWhithoutDashesAndSkipNumberOnlyTokens(keywords)
        return keywordHashSet
    

    # throws Exception
    @java_hints(file="str", data="str")
    def savePage(self, file, data):
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().STATICPAGEGENERATIONLOGGING):
            self.logUtil.putF("Creating File: " + (file if file is not None else "null"), self, "generateAll()")
        newFile = AbFile.createAbFile(file)
        if newFile.exists():
            newFile.delete()
        newFile.createNewFile()
        if newFile.exists():
            idOutData = DataOutputStreamFactory.getInstance().getInstanceForAbFile(newFile)
            idOutData.writeBytes(data)
            idOutData.flush()
            StreamUtil.getInstance().close(idOutData)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().STATICPAGEGENERATIONLOGGING):
                self.logUtil.putF("Wrote Total Bytes: " + unicode(newFile.length()), self, "generateAll()")
        else:
            raise Exception("Could Not Create: " + (file if file is not None else "null"))
    

    # throws Exception
    @java_hints(keywordData="str", keywordFilenameHashMap="HashMap", vector="BasicArrayList", staticPath="AbPath")
    def create(self, keywordData, keywordFilenameHashMap, vector, staticPath):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.control.search.SearchParams import SearchParams
        from ab.org.allbinary.logic.io.InputOutputTypeData import InputOutputTypeData
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.SpecialCharacterUtil import SpecialCharacterUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.views.generic.inventory.InventorySearchUtil import InventorySearchUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        hashMap = SpecialCharacterUtil.getHashMap()
        hashMap.put(CommonSeps.getInstance().SPACE, StringUtil.getInstance().EMPTY_STRING)
        pageName = Replace(hashMap).all(keywordData)
        searchParams = self.searchRequest.getParams()
        searchParams.add(self.basicItemData.KEYWORDS, keywordData)
        searchParams.setStartPage(CommonPhoneStrings.getInstance().ZERO)
        self.searchRequest.setParams(searchParams)
        self.searchRequest.setFileBaseName(pageName)
        abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        inventorySearchUtil = InventorySearchUtil.getInstance()
        productListingPages = inventorySearchUtil.search(abeClientInformation, self.searchRequest, vector)
        for index in range(0, len(productListingPages)):
            if productListingPages[index] is None:
                break
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().STATICPAGEGENERATIONLOGGING):
                self.logUtil.putF("Saving Listing: " + unicode(index), self, "generateAll()")
            indexStr = StringUtil.getInstance().EMPTY_STRING
            if index > 0:
                indexStr = unicode(int(index))
            keywordFilenameHashMap.put(keywordData, (pageName if pageName is not None else "null") + (indexStr if indexStr is not None else "null"))
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(unicode(staticPath))
            stringBuffer.append(pageName)
            stringBuffer.append(indexStr)
            stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
            stringBuffer.append(InputOutputTypeData.getInstance().DEFAULT)
            file = unicode(stringBuffer)
            if not ((getattr(self.directory, "create_j1_1", self.directory.create) if type(self.directory).__name__ == "Directory" else self.directory.create)(staticPath)):
                raise Exception("Could Not Create Directory: " + java_str(staticPath))
            self.savePage(file, productListingPages[index])
    

    @java_hints(storeFront="StoreFrontInterface", keywordFilenameHashMap="HashMap")
    def addStaticPageInfoToDatabase(self, storeFront, keywordFilenameHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        keywordHashSet = keywordFilenameHashMap.keySet()
        keywordArray = keywordHashSet.toArray()
        size = len(keywordArray)
        for index in range(0, size):
            insertVector = BasicArrayListD()
            keywordData = keywordArray[index]
            fileName = keywordFilenameHashMap.get(keywordData)
            insertVector.add(storeFront.getName())
            insertVector.add(keywordData)
            insertVector.add(fileName)
            self.staticPages.insert(insertVector)
    

    # throws Exception
    def generateAll_j0(self):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.HashSet import HashSet
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.views.generic.inventory.InventorySearchUtil import InventorySearchUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            storeFront = self.searchRequest.getStoreFront()
            stringBuffer = StringMaker()
            stringBuffer.append(URLGLOBALS.getWebappPath())
            stringBuffer.append(storeFront.getName())
            stringBuffer.append(AbPathData.getInstance().SEPARATOR)
            stringBuffer.append(storeFront.getStaticPath())
            staticPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().STATICPAGEGENERATIONLOGGING):
                self.logUtil.putF("Store Static Pages Path: " + java_str(staticPath), self, "generateAll()")
            keywordHashSet = self.getHashSet(storeFront)
            keywordArray = keywordHashSet.toArray()
            size = len(keywordArray)
            keywordFilenameHashMap = StdUtil.getInstance().createHashMap()
            if size == 0:
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append("Products For ")
                stringBuffer.append(storeFront.getName())
                stringBuffer.append(" Store Not Found")
                return unicode(stringBuffer)
            inventorySearchUtil = InventorySearchUtil.getInstance()
            vector = inventorySearchUtil.getBasicItemIdColumn(self.searchRequest)
            for index in range(0, size):
                keywordData = keywordArray[index]
                if len(keywordData) > 1:
                    self.create(keywordData, keywordFilenameHashMap, vector, staticPath)
            self.addStaticPageInfoToDatabase(storeFront, keywordFilenameHashMap)
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append("Static Files Generated Successfully For ")
            stringBuffer.append(storeFront.getName())
            stringBuffer.append(" it used packages ")
            stringBuffer.append(storeFront.getPackageLocation())
            stringBuffer.append(self.INVENTORY)
            return unicode(stringBuffer)
        except Exception as e:
            raise e
    

    # throws Exception
    @java_hints(storeName="str")
    def generateAll_j1(self, storeName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            stringBuffer = StringMaker()
            if storeName is not None:
                if java_compare_to(storeName, GLOBALS2.GENERATEALLSTORES) != 0:
                    self.searchRequest.setStoreFront(self.storeFronts.getStoreFrontInterface(storeName))
                    stringBuffer.append(self.generateAll())
                    stringBuffer.append("<br />")
                else:
                    storeFrontVector = self.storeFronts.getStoreFrontNames()
                    size = storeFrontVector.size()
                    for index in range(0, size):
                        storeName = storeFrontVector.get(index)
                        self.searchRequest.setStoreFront(self.storeFronts.getStoreFrontInterface(storeName))
                        stringBuffer.append(self.generateAll())
                        stringBuffer.append("<br />")
            else:
                return "Generation Failed No Store Specified<br/>"
            stringBuffer.append("All Static Pages Generated<br/>")
            return unicode(stringBuffer)
        except Exception as e:
            raise e

    def generateAll(self, *args):
        implementation = ProductListing.__dict__.get("generateAll_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ProductListing)(*args)
        return super(ProductListing, self).generateAll(*args)
# from java.util.HashMap import HashMap
# from java.util.HashSet import HashSet
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntity import StoreFrontsEntity
# from org.allbinary.data.tables.staticpages.StaticPagesEntity import StaticPagesEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.search.SearchParams import SearchParams
# from org.allbinary.logic.control.search.SearchRequest import SearchRequest
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
# from org.allbinary.logic.io.InputOutputTypeData import InputOutputTypeData
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.SpecialCharacterUtil import SpecialCharacterUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.string.tokens.UniqueTokens import UniqueTokens
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from views.generic.inventory.InventoryColumnUtil import InventoryColumnUtil
# from views.generic.inventory.InventorySearchUtil import InventorySearchUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


