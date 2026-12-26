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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import datetime
from ab.java.util.Calendar import Calendar
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class DownloadableItemView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "downloadableItem" not in vars(self): self.downloadableItem = None
    

    @java_hints(downloadableItem="DownloadableItem")
    def __init__(self, downloadableItem):
        DownloadableItemView._init_fields(self)
        self.downloadableItem = downloadableItem
    

    # throws Exception
    @java_hints(document="Document")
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
        hashMap.put(DownloadItemData.VALID_TIME_YEARS, ((_jw if [_jw for _jw in (yearDelta - year,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        hashMap.put(DownloadItemData.VALID_TIME_MONTHS, ((_jw if [_jw for _jw in (monthDelta - month,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        hashMap.put(DownloadItemData.VALID_TIME_DAYS, ((_jw if [_jw for _jw in (dayDelta - day,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        hashMap.put(DownloadItemData.VALID_TIME_HOURS, ((_jw if [_jw for _jw in (hourDelta - hour,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        hashMap.put(DownloadItemData.VALID_TIME_MINUTES, ((_jw if [_jw for _jw in (minuteDelta - minute,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        hashMap.put(DownloadItemData.VALID_TIME_SECONDS, ((_jw if [_jw for _jw in (secondDelta - second,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        keySet = hashMap.keySet()
        node = document.createElement(DownloadItemData.NAME)
        stringUtil = StringUtil.getInstance()
        nameArray = keySet.toArray()
        size = len(nameArray)
        for index in range(0, size):
            name = nameArray[index]
            value = hashMap.get(name)
            value = stringUtil.getNonNull(value)
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, name, value))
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


