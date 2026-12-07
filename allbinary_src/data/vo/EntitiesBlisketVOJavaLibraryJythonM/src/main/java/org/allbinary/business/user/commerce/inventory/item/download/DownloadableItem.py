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


class DownloadableItem(object):

    def _init_fields(self):
        if "id" not in vars(self): self.id = None
        if "basicItemId" not in vars(self): self.basicItemId = None
        if "enabled" not in vars(self): self.enabled = None
        if "system" not in vars(self): self.system = None
        if "platform" not in vars(self): self.platform = None
        if "specialName" not in vars(self): self.specialName = None
        if "version" not in vars(self): self.version = None
        if "changes" not in vars(self): self.changes = None
        if "licenseFile" not in vars(self): self.licenseFile = None
        if "file" not in vars(self): self.file = None
        if "size" not in vars(self): self.size = None
        if "validTime" not in vars(self): self.validTime = None
        if "retries" not in vars(self): self.retries = None

    def __init__(self, *args):
        if len(args) == 1:
            DownloadableItem.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            DownloadableItem._constructor1_1(self, *args)
        else:
            DownloadableItem._constructor1_2(self, *args)
    

    def _constructor1_1(self, id):
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.data.generator.ProductIdGenerator import ProductIdGenerator
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        DownloadableItem._init_fields(self)
        EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        self.id = ProductIdGenerator().getNext()
        self.basicItemId = id
        self.enabled = EntryData.getInstance().YES
        self.system = "Java"
        self.platform = "Android"
        self.specialName = EMPTY_STRING
        self.version = EMPTY_STRING
        self.changes = EMPTY_STRING
        self.licenseFile = EMPTY_STRING
        self.file = EMPTY_STRING
        self.size = unicode(0)
        self.validTime = unicode(0)
        self.retries = EMPTY_STRING
    

    def _constructor1_2(self, hashMap):
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.time.TimeUtil import TimeUtil
        DownloadableItem._init_fields(self)
        self.id = hashMap.get(DownloadItemData.ID)
        self.basicItemId = hashMap.get(BasicItemData.getInstance().ID)
        self.enabled = hashMap.get(EntryData.getInstance().ENABLE)
        self.system = hashMap.get(DownloadItemData.SYSTEM)
        self.platform = hashMap.get(DownloadItemData.PLATFORM)
        self.specialName = hashMap.get(DownloadItemData.SPECIAL_NAME)
        self.version = hashMap.get(DownloadItemData.VERSION)
        self.changes = hashMap.get(DownloadItemData.CHANGES)
        self.licenseFile = hashMap.get(DownloadItemData.LICENSE_FILE)
        self.file = hashMap.get(DownloadItemData.FILE)
        value = hashMap.get(DownloadItemData.SIZE)
        if not (StringValidationUtil.getInstance().isEmpty(value)):
            self.size = unicode(value)
        else:
            self.size = int(0)
        validTime = hashMap.get(DownloadItemData.VALID_TIME)
        if not (StringValidationUtil.getInstance().isEmpty(validTime)):
            self.validTime = unicode(validTime)
        else:
            totalYears = hashMap.get(DownloadItemData.VALID_TIME_YEARS)
            totalMonths = hashMap.get(DownloadItemData.VALID_TIME_MONTHS)
            totalDays = hashMap.get(DownloadItemData.VALID_TIME_DAYS)
            totalHours = hashMap.get(DownloadItemData.VALID_TIME_HOURS)
            totalMinutes = hashMap.get(DownloadItemData.VALID_TIME_MINUTES)
            totalSeconds = hashMap.get(DownloadItemData.VALID_TIME_SECONDS)
            totalTime = TimeUtil.getInstance().getTotalTime(totalYears, totalMonths, totalDays, totalHours, totalMinutes, totalSeconds)
            self.validTime = int(totalTime)
        self.retries = hashMap.get(DownloadItemData.RETRIES)
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        calendar = Calendar.getInstance()
        time = unicode(int(calendar.getTimeInMillis()))
        values = BasicArrayListD()
        values.add(self.getId())
        values.add(self.basicItemId)
        values.add(self.enabled)
        values.add(self.getSpecialName())
        values.add(self.getVersion())
        values.add(self.getChanges())
        values.add(self.getSystem())
        values.add(self.getPlatform())
        values.add(self.getLicenseFile())
        values.add(self.getFile())
        values.add(unicode(self.getSize()))
        values.add(unicode(self.getValidTime()))
        values.add(self.getRetries())
        values.add(time)
        values.add(time)
        return values
    

    def toHashMap(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        values = StdUtil.getInstance().createHashMap()
        values.put(DownloadItemData.ID, self.getId())
        values.put(BasicItemData.getInstance().ID, self.basicItemId)
        values.put(EntryData.getInstance().ENABLE, self.enabled)
        values.put(DownloadItemData.SYSTEM, self.getSystem())
        values.put(DownloadItemData.PLATFORM, self.getPlatform())
        values.put(DownloadItemData.SPECIAL_NAME, self.getSpecialName())
        values.put(DownloadItemData.VERSION, self.getVersion())
        values.put(DownloadItemData.CHANGES, self.getChanges())
        values.put(DownloadItemData.LICENSE_FILE, self.getLicenseFile())
        values.put(DownloadItemData.FILE, self.getFile())
        values.put(DownloadItemData.SIZE, unicode(self.getSize()))
        values.put(DownloadItemData.VALID_TIME, unicode(self.getValidTime()))
        values.put(DownloadItemData.RETRIES, self.getRetries())
        calendar = Calendar.getInstance()
        time = unicode(unicode(int(calendar.getTimeInMillis())))
        values.put(EntryData.getInstance().LASTMODIFIED, time)
        return values
    

    def getId(self):
        return self.id
    

    def getSystem(self):
        return self.system
    

    def getPlatform(self):
        return self.platform
    

    def getSpecialName(self):
        return self.specialName
    

    def getVersion(self):
        return self.version
    

    def getChanges(self):
        return self.changes
    

    def getLicenseFile(self):
        return self.licenseFile
    

    def getFile(self):
        return self.file
    

    def getSize(self):
        return self.size
    

    def getValidTime(self):
        return self.validTime
    

    def getRetries(self):
        return self.retries
# from java.util.Calendar import Calendar
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.data.generator.ProductIdGenerator import ProductIdGenerator
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.time.TimeUtil import TimeUtil


