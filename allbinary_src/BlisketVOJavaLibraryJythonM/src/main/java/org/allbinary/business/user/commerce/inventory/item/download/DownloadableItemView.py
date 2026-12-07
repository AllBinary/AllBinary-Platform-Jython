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
# package org.allbinary.business.user.commerce.inventory.item.download

from __future__ import absolute_import, division, print_function, unicode_literals

import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class DownloadableItemView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "downloadableItem" not in vars(self): self.downloadableItem = None
    

    def __init__(self, downloadableItem):
        DownloadableItemView._init_fields(self)
        self.downloadableItem = downloadableItem
    

    # throws Exception
    def toXmlNode(self, document):
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRODUCTSEARCHLOGGING):
            self.logUtil.putF(self.commonStrings.START, self, "toXmlNode")
        hashMap = self.downloadableItem.toHashMap()
        totalTime = int(self.downloadableItem.getValidTime())
        calendar = Calendar.getInstance()
        year = calendar.get(Calendar.YEAR)
        month = calendar.get(Calendar.MONTH)
        day = calendar.get(Calendar.DAY_OF_MONTH)
        hour = calendar.get(Calendar.HOUR)
        minute = calendar.get(Calendar.MINUTE)
        second = calendar.get(Calendar.SECOND)
        calendar.setTimeInMillis(calendar.getTimeInMillis() + totalTime)
        yearDelta = calendar.get(Calendar.YEAR)
        monthDelta = calendar.get(Calendar.MONTH)
        dayDelta = calendar.get(Calendar.DAY_OF_MONTH)
        hourDelta = calendar.get(Calendar.HOUR)
        minuteDelta = calendar.get(Calendar.MINUTE)
        secondDelta = calendar.get(Calendar.SECOND)
        hashMap.put(DownloadItemData.VALID_TIME_YEARS, unicode(yearDelta - year))
        hashMap.put(DownloadItemData.VALID_TIME_MONTHS, unicode(monthDelta - month))
        hashMap.put(DownloadItemData.VALID_TIME_DAYS, unicode(dayDelta - day))
        hashMap.put(DownloadItemData.VALID_TIME_HOURS, unicode(hourDelta - hour))
        hashMap.put(DownloadItemData.VALID_TIME_MINUTES, unicode(minuteDelta - minute))
        hashMap.put(DownloadItemData.VALID_TIME_SECONDS, unicode(secondDelta - second))
        keySet = hashMap.keySet()
        node = document.createElement(DownloadItemData.NAME)
        stringUtil = StringUtil.getInstance()
        nameArray = keySet.toArray()
        size = len(nameArray)
        for index in range(0, size):
            name = nameArray[index]
            value = hashMap.get(name)
            value = stringUtil.getNonNull(value)
            node.appendChild(ModDomHelper.createNameValueNodes(document, name, value))
        return node
    

    def toXmlDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    def view(self):
        return None
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


