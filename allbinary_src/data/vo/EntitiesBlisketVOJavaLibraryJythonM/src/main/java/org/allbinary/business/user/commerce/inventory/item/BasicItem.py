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
# package org.allbinary.business.user.commerce.inventory.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import datetime
from ab.java.util.Calendar import Calendar
from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface


class BasicItem(ItemInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "itemId" not in vars(self): self.itemId = None
        if "number" not in vars(self): self.number = None
        if "inBaskets" not in vars(self): self.inBaskets = None
        if "weight" not in vars(self): self.weight = None
        if "enabled" not in vars(self): self.enabled = None
        if "newOrUsed" not in vars(self): self.newOrUsed = None
        if "summary" not in vars(self): self.summary = None
        if "distributor" not in vars(self): self.distributor = None
        if "idUsedByDistributor" not in vars(self): self.idUsedByDistributor = None
        if "producedBy" not in vars(self): self.producedBy = None
        if "productionDate" not in vars(self): self.productionDate = None
        if "startProductionDate" not in vars(self): self.startProductionDate = None
        if "description" not in vars(self): self.description = None
        if "keywords" not in vars(self): self.keywords = None
        if "category" not in vars(self): self.category = None
        if "type_" not in vars(self): self.type_ = None
        if "smallImage" not in vars(self): self.smallImage = None
        if "mediumImage" not in vars(self): self.mediumImage = None
        if "largeImage" not in vars(self): self.largeImage = None
        if "price" not in vars(self): self.price = None
        if "comment" not in vars(self): self.comment = None
        if "customs" not in vars(self): self.customs = None
        if "downloads" not in vars(self): self.downloads = None
        if "groups" not in vars(self): self.groups = None
        if "options" not in vars(self): self.options = None
        if "permissions" not in vars(self): self.permissions = None
        if "specials" not in vars(self): self.specials = None
        if "downloadable" not in vars(self): self.downloadable = False
        if "timeEntered" not in vars(self): self.timeEntered = None
        if "lastModified" not in vars(self): self.lastModified = None

    def __init__(self, *args):
        if len(args) == 1:
            BasicItem._constructor1(self, *args)
        elif len(args) == 0:
            BasicItem._constructor0(self, *args)
    

    @java_hints(itemHashMap="HashMap")
    def _constructor1(self, itemHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        BasicItem._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF(self.commonStrings.START, self, "Constructor(HashMap)")
        self.itemId = itemHashMap.get(self.basicItemData.ID)
        self.number = itemHashMap.get(self.basicItemData.NUMBER)
        self.inBaskets = itemHashMap.get(self.basicItemData.INBASKETS)
        self.weight = itemHashMap.get(self.basicItemData.WEIGHT)
        self.enabled = itemHashMap.get(EntryData.getInstance().ENABLE)
        self.newOrUsed = itemHashMap.get(self.basicItemData.NEWORUSED)
        self.summary = itemHashMap.get(self.basicItemData.SUMMARY)
        self.distributor = itemHashMap.get(self.basicItemData.DISTRIBUTOR)
        self.idUsedByDistributor = itemHashMap.get(self.basicItemData.IDUSEDBYDISTRIBUTOR)
        self.producedBy = itemHashMap.get(self.basicItemData.PRODUCEDBY)
        self.productionDate = itemHashMap.get(self.basicItemData.PRODUCTIONDATE)
        self.startProductionDate = itemHashMap.get(self.basicItemData.STARTPRODUCTIONDATE)
        self.description = itemHashMap.get(self.basicItemData.DESCRIPTION)
        self.keywords = itemHashMap.get(self.basicItemData.KEYWORDS)
        self.category = itemHashMap.get(self.basicItemData.CATEGORY)
        self.type_ = itemHashMap.get(self.basicItemData.TYPE)
        self.smallImage = itemHashMap.get(self.basicItemData.SMALLIMAGE)
        self.mediumImage = itemHashMap.get(self.basicItemData.MEDIUMIMAGE)
        self.largeImage = itemHashMap.get(self.basicItemData.LARGEIMAGE)
        self.timeEntered = itemHashMap.get(EntryData.getInstance().TIMECREATED)
        self.lastModified = itemHashMap.get(EntryData.getInstance().LASTMODIFIED)
        self.price = Money(itemHashMap.get(self.basicItemData.PRICE))
        self.comment = itemHashMap.get(self.basicItemData.COMMENT)
        self.customs = itemHashMap.get(self.basicItemData.CUSTOMS)
        self.setDownloads(itemHashMap.get(self.basicItemData.DOWNLOADS))
        self.groups = itemHashMap.get(self.basicItemData.GROUPS)
        self.options = itemHashMap.get(self.basicItemData.OPTIONS)
        self.permissions = itemHashMap.get(self.basicItemData.PERMISSIONS)
        self.specials = itemHashMap.get(self.basicItemData.SPECIALS)
    

    def _constructor0(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.data.generator.ProductIdGenerator import ProductIdGenerator
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        BasicItem._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        EMPTY = StringUtil.getInstance().EMPTY_STRING
        self.itemId = ProductIdGenerator().getNext()
        self.number = CommonPhoneStrings.getInstance().ZERO
        self.inBaskets = EMPTY
        self.weight = EMPTY
        self.enabled = EMPTY
        self.newOrUsed = EMPTY
        self.summary = EMPTY
        self.distributor = EMPTY
        self.idUsedByDistributor = EMPTY
        self.producedBy = EMPTY
        self.productionDate = EMPTY
        self.startProductionDate = EMPTY
        self.description = EMPTY
        self.keywords = EMPTY
        self.category = EMPTY
        self.type_ = EMPTY
        self.smallImage = EMPTY
        self.mediumImage = EMPTY
        self.largeImage = EMPTY
        self.timeEntered = EMPTY
        self.lastModified = EMPTY
        self.price = Money()
        self.comment = EMPTY
        self.customs = EMPTY
        self.setDownloads(EMPTY)
        self.groups = EMPTY
        self.options = EMPTY
        self.permissions = EMPTY
        self.specials = EMPTY
    

    @java_hints(itemId="str")
    def setId(self, itemId):
        self.itemId = itemId
    

    @java_hints(number="str")
    def setNumber(self, number):
        self.number = number
    

    @java_hints(value="str")
    def setInBaskets(self, value):
        self.inBaskets = value
    

    @java_hints(value="str")
    def setWeight(self, value):
        self.weight = value
    

    @java_hints(value="str")
    def setNewOrUsed(self, value):
        self.newOrUsed = value
    

    @java_hints(value="str")
    def setSummary(self, value):
        self.summary = value
    

    @java_hints(value="str")
    def setDistributor(self, value):
        self.distributor = value
    

    @java_hints(value="str")
    def setIdUsedByDistributor(self, value):
        self.idUsedByDistributor = value
    

    @java_hints(value="str")
    def setProducedBy(self, value):
        self.producedBy = value
    

    @java_hints(value="str")
    def setProductionDate(self, value):
        self.productionDate = value
    

    @java_hints(value="str")
    def setStartProductionDate(self, value):
        self.startProductionDate = value
    

    @java_hints(value="str")
    def setDescription(self, value):
        self.description = value
    

    @java_hints(value="str")
    def setKeywords(self, value):
        self.keywords = value
    

    @java_hints(value="str")
    def setCategory(self, value):
        self.category = value
    

    @java_hints(value="str")
    def setType(self, value):
        self.type_ = value
    

    @java_hints(value="str")
    def setSmallImage(self, value):
        self.smallImage = value
    

    @java_hints(value="str")
    def setMediumImage(self, value):
        self.mediumImage = value
    

    @java_hints(value="str")
    def setLargeImage(self, value):
        self.largeImage = value
    

    @java_hints(value="str")
    def setTimeEntered(self, value):
        self.timeEntered = value
    

    @java_hints(value="str")
    def setLastModified(self, value):
        self.lastModified = value
    

    @java_hints(value="Money")
    def setPrice(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        self.price = value
    

    @java_hints(value="str")
    def setComment(self, value):
        self.comment = value
    

    @java_hints(value="str")
    def setCustoms(self, value):
        self.customs = value
    

    @java_hints(value="str")
    def setDownloads(self, value):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        self.downloads = value
        if not (StringValidationUtil.getInstance().isEmpty(self.downloads)):
            downloadInteger = int(self.downloads)
            if int(downloadInteger) != 0:
                self.setDownloadable(True)
    

    @java_hints(value="str")
    def setGroups(self, value):
        self.groups = value
    

    @java_hints(value="str")
    def setOptions(self, value):
        self.options = value
    

    @java_hints(value="str")
    def setPermissions(self, value):
        self.permissions = value
    

    @java_hints(value="str")
    def setSpecials(self, value):
        self.specials = value
    

    @java_hints(value="str")
    def setEnabled(self, value):
        self.enabled = value
    

    def getId(self):
        return self.itemId
    

    def getNumber(self):
        return self.number
    

    def getInBaskets(self):
        return self.inBaskets
    

    def getWeight(self):
        return self.weight
    

    def getNewOrUsed(self):
        return self.newOrUsed
    

    def getSummary(self):
        return self.summary
    

    def getDistributor(self):
        return self.distributor
    

    def getIdUsedByDistributor(self):
        return self.idUsedByDistributor
    

    def getProducedBy(self):
        return self.producedBy
    

    def getProductionDate(self):
        return self.productionDate
    

    def getStartProductionDate(self):
        return self.startProductionDate
    

    def getDescription(self):
        return self.description
    

    def getKeywords(self):
        return self.keywords
    

    def getCategory(self):
        return self.category
    

    def getType(self):
        return self.type_
    

    def getSmallImage(self):
        return self.smallImage
    

    def getMediumImage(self):
        return self.mediumImage
    

    def getLargeImage(self):
        return self.largeImage
    

    def getTimeEntered(self):
        return self.timeEntered
    

    def getLastModified(self):
        return self.lastModified
    

    def getPrice(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.price
    

    def getComment(self):
        return self.comment
    

    def getCustoms(self):
        return self.customs
    

    def getDownloads(self):
        return self.downloads
    

    def getGroups(self):
        return self.groups
    

    def getOptions(self):
        return self.options
    

    def getPermissions(self):
        return self.permissions
    

    def getSpecials(self):
        return self.specials
    

    @java_hints(downloadable="bool")
    def setDownloadable(self, downloadable):
        self.downloadable = downloadable
    

    def isDownloadable(self):
        return self.downloadable
    

    def getEnabled(self):
        return self.enabled
    

    def getTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        itemTotal = Money(self.price)
        (getattr(itemTotal, "multiply_j1_2", itemTotal.multiply) if type(itemTotal).__name__ == "Money" else itemTotal.multiply)(int(int(self.number)))
        return itemTotal
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF(self.commonStrings.START, self, "toHashMap")
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(self.basicItemData.ID, self.itemId)
        hashMap.put(self.basicItemData.NUMBER, self.number)
        hashMap.put(self.basicItemData.INBASKETS, self.inBaskets)
        hashMap.put(self.basicItemData.WEIGHT, self.weight)
        hashMap.put(EntryData.getInstance().ENABLE, self.enabled)
        hashMap.put(self.basicItemData.NEWORUSED, self.newOrUsed)
        hashMap.put(self.basicItemData.SUMMARY, self.summary)
        hashMap.put(self.basicItemData.DISTRIBUTOR, self.distributor)
        hashMap.put(self.basicItemData.IDUSEDBYDISTRIBUTOR, self.idUsedByDistributor)
        hashMap.put(self.basicItemData.PRODUCEDBY, self.producedBy)
        hashMap.put(self.basicItemData.PRODUCTIONDATE, self.productionDate)
        hashMap.put(self.basicItemData.STARTPRODUCTIONDATE, self.startProductionDate)
        hashMap.put(self.basicItemData.DESCRIPTION, self.description)
        hashMap.put(self.basicItemData.KEYWORDS, self.keywords)
        hashMap.put(self.basicItemData.CATEGORY, self.category)
        hashMap.put(self.basicItemData.TYPE, self.type_)
        hashMap.put(self.basicItemData.SMALLIMAGE, self.smallImage)
        hashMap.put(self.basicItemData.MEDIUMIMAGE, self.mediumImage)
        hashMap.put(self.basicItemData.LARGEIMAGE, self.largeImage)
        calendar = Calendar.getInstance()
        time = unicode(int(calendar.getTimeInMillis()))
        hashMap.put(EntryData.getInstance().LASTMODIFIED, time)
        hashMap.put(self.basicItemData.PRICE, unicode(self.price))
        hashMap.put(self.basicItemData.COMMENT, self.comment)
        hashMap.put(self.basicItemData.CUSTOMS, self.customs)
        hashMap.put(self.basicItemData.DOWNLOADS, self.getDownloads())
        hashMap.put(self.basicItemData.GROUPS, self.groups)
        hashMap.put(self.basicItemData.OPTIONS, self.options)
        hashMap.put(self.basicItemData.PERMISSIONS, self.permissions)
        hashMap.put(self.basicItemData.SPECIALS, self.specials)
        return hashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF(self.commonStrings.START, self, "toVector")
        values = BasicArrayListD()
        values.add(self.itemId)
        values.add(self.number)
        values.add(self.inBaskets)
        values.add(self.weight)
        values.add(self.enabled)
        values.add(self.newOrUsed)
        values.add(self.summary)
        values.add(self.distributor)
        values.add(self.idUsedByDistributor)
        values.add(self.producedBy)
        values.add(self.productionDate)
        values.add(self.startProductionDate)
        values.add(self.description)
        values.add(self.keywords)
        values.add(self.category)
        values.add(self.type_)
        values.add(self.getSmallImage())
        values.add(self.getMediumImage())
        values.add(self.getLargeImage())
        calendar = Calendar.getInstance()
        time = unicode(int(calendar.getTimeInMillis()))
        values.add(time)
        values.add(time)
        values.add(unicode(self.price))
        values.add(self.comment)
        values.add(self.customs)
        values.add(self.getDownloads())
        values.add(self.groups)
        values.add(self.options)
        values.add(self.permissions)
        values.add(self.specials)
        return values
    

    # throws Exception
    def getKey(self):
        return self.getId()
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException
# from org.allbinary.data.generator.ProductIdGenerator import ProductIdGenerator
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData


