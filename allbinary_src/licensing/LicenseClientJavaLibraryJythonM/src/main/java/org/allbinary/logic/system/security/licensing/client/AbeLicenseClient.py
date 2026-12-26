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
# package org.allbinary.logic.system.security.licensing.client

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class AbeLicenseClient(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.MINSERVERS = 3
    

    def __init__(self):
        AbeLicenseClient._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def get(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.client.XmlRpcAbeLicenseRetrievalClient import XmlRpcAbeLicenseRetrievalClient
        from ab.org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.AbeLicenseInterface import AbeLicenseInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(self.lockObject):
            try:
                self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.GET)
                xmlRpcAbeLicenseClient = XmlRpcAbeLicenseRetrievalClient(abeClientInformation)
                abeLicenseInterface = xmlRpcAbeLicenseClient.get(None)
                licenseId = abeLicenseInterface.getLicenseId()
                servers = abeLicenseInterface.getServers()
                isNewLicenseId = False
                isBetterServerList = False
                stringValidationUtil = StringValidationUtil.getInstance()
                if stringValidationUtil.isEmpty(abeClientInformation.getLicenseId()) and not (abeClientInformation.isSameId(licenseId)):
                    isNewLicenseId = True
                if servers.size() >= self.MINSERVERS and abeClientInformation.isLargerOrDifferentServerList(servers):
                    isBetterServerList = True
                if isBetterServerList or isNewLicenseId:
                    initInfo = LicenseInitInfoUtil.getInstance().read()
                    initInfo.setLicenseId(licenseId)
                    initInfo.setServerList(servers)
                    LicenseInitInfoUtil.getInstance().write(initInfo)
                    abeClientInformation.init()
                self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.GET)
                return abeLicenseInterface
            except Exception as e:
                raise e
# from org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
# from org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.AbeLicenseInterface import AbeLicenseInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.BasicArrayList import BasicArrayList


