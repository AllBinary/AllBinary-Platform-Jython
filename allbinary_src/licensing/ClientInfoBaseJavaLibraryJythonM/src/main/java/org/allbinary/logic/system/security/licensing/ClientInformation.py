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
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


# This is the information sent to the license server
class ClientInformation(AbeClientInformationInterface):

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.os.NoOperatingSystem import NoOperatingSystem
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.operatingSystemInterface = NoOperatingSystem.NO_OPERATING_SYSTEM
        self.tsUtil = TsUtil.getInstance()
        if "name" not in vars(self): self.name = None
        if "shortName" not in vars(self): self.shortName = None
        if "version" not in vars(self): self.version = None
        if "specialName" not in vars(self): self.specialName = None
        self.hardSale = True
        self.licenseId = StringUtil.getInstance().EMPTY_STRING
        self.licenseServers = BasicArrayListUtil.getInstance().getImmutableInstance()
    

    def __init__(self, name, version, specialName, shortName):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        ClientInformation._init_fields(self)
        self.name = name
        self.version = version
        self.specialName = specialName
        self.shortName = unicode(StringMaker().append(shortName).append(CommonSeps.getInstance().UNDERSCORE).append(version))
        self.init()
    

    def init(self):
        pass
    

    def getOperatingSystemInterface(self):
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        return self.operatingSystemInterface
    

    def getName(self):
        return self.name
    

    def getSpecialName(self):
        return self.specialName
    

    def getVersion(self):
        return self.version
    

    def getLicenseId(self):
        return self.licenseId
    

    def getLicenseServers(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.licenseServers
    

    def getLicenseServer(self, index):
        return self.licenseServers.objectArray[index]
    

    def getNumberOfLicenseServers(self):
        return self.licenseServers.size()
    

    def toHashtable(self):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationData import AbeClientInformationData
        from ab.org.allbinary.logic.system.hardware.HardwareInterface import HardwareInterface
        from ab.org.allbinary.logic.system.hardware.SystemHardwareFactory import SystemHardwareFactory
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        abeClientInformationData = AbeClientInformationData.getInstance()
        genericOperatingSystem = self.getOperatingSystemInterface()
        clientInfoHashtable = StdUtil.getInstance().createHashtable()
        clientInfoHashtable.put(abeClientInformationData.NAME, self.name)
        clientInfoHashtable.put(abeClientInformationData.VERSION, self.version)
        clientInfoHashtable.put(abeClientInformationData.SPECIALNAME, self.specialName)
        clientInfoHashtable.put(abeClientInformationData.LICENSEID, self.getLicenseId())
        clientInfoHashtable.put(abeClientInformationData.OSNAME, genericOperatingSystem.getName())
        clientInfoHashtable.put(abeClientInformationData.OSARCH, genericOperatingSystem.getArch())
        clientInfoHashtable.put(abeClientInformationData.OSVERSION, genericOperatingSystem.getVersion())
        clientInfoHashtable.put(abeClientInformationData.OS, unicode(genericOperatingSystem))
        hardwareInterface = SystemHardwareFactory.getInstance().getInstance(genericOperatingSystem)
        hardwareString = unicode(hardwareInterface)
        clientInfoHashtable.put(abeClientInformationData.HARDWARE, hardwareString)
        return clientInfoHashtable
    

    def isSameId(self, alicenseId):
        if ((self.getLicenseId() > alicenseId) - (self.getLicenseId() < alicenseId)) == 0:
            return True
        else:
            return False
    

    def isLargerOrDifferentServerList(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = list_.size() - 1
        currentSize = self.licenseServers.size() - 1
        if size > currentSize:
            return True
        for index in range(size, 0 - 1, -1):
            newServerName = list_.objectArray[index]
            for index2 in range(currentSize, 0 - 1, -1):
                nextOldServerName = self.licenseServers.objectArray[index]
                if ((newServerName > nextOldServerName) - (newServerName < nextOldServerName)) != 0:
                    return True
        return False
    

    def setHardSale(self, hardSale):
        self.hardSale = hardSale
    

    def isHardSale(self):
        return self.hardSale
    

    def setOperatingSystemInterface(self, operatingSystemInterface):
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        self.operatingSystemInterface = operatingSystemInterface
    

    def setLicenseId(self, licenseId):
        self.licenseId = licenseId
    

    def setLicenseServers(self, licenseServers):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.licenseServers = licenseServers
    

    def toShortString(self):
        return self.shortName
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.hardware.HardwareInterface import HardwareInterface
# from org.allbinary.logic.system.hardware.SystemHardwareFactory import SystemHardwareFactory
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.NoOperatingSystem import NoOperatingSystem
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


