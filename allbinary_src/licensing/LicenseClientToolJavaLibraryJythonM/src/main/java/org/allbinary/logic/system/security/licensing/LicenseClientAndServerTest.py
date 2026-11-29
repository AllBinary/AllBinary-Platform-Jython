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

import threading


class LicenseClientAndServerTest(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.vector = BasicArrayListD()
    

    def __init__(self, options):
        from ab.org.allbinary.logic.system.security.licensing.PrintLicenseInitInfo import PrintLicenseInitInfo
        from ab.org.allbinary.logic.system.security.licensing.PrintLicenseInitInfo import PrintLicenseInitInfo
        from ab.java.io.File import File
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        LicenseClientAndServerTest._init_fields(self)
        LicenseInitInfoUtil.getInstance().setFilePath(PrintLicenseInitInfo.PATH + PATH_GLOBALS.getInstance().INIT_PATH)
        for index in range(1, len(options)):
            self.vector.add(options[index])
        if len(options) < 2:
            file = File(unicode(PrintLicenseInitInfo.PATH) + "testlicenseservers.txt")
            reader = FileReader(file)
            lineNumberReader = LineNumberReader(reader)
            while lineNumberReader.ready():
                self.vector.add(lineNumberReader.readLine())
    

    def test(self):
        with self._lock:
            return LicenseClientAndServerTest.__dict__["_test_unlocked"].__get__(self, LicenseClientAndServerTest)()

    def _test_unlocked(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.logic.system.security.licensing.client.XmlRpcAbeLicenseRetrievalClient import XmlRpcAbeLicenseRetrievalClient
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        try:
            list_ = BasicArrayListD()
            TESTING = "Testing with new licence:<br/>"
            PROCESSING = "Processing: <br/>"
            END = "<br/>End<br/>"
            RESULT = "Test Result: "
            size = self.vector.size()
            for index in range(0, size):
                stringBuffer.append(TESTING)
                serverName = self.vector.get(index)
                try:
                    licenseInitInfo = LicenseInitInfo()
                    licenseInitInfo.addServer(serverName)
                    LicenseInitInfoUtil.getInstance().write(licenseInitInfo)
                    abeClientInformation = AbeClientInformationInterfaceFactory.getInstance()
                    xmlRpcAbeLicenseClient = XmlRpcAbeLicenseRetrievalClient(abeClientInformation)
                    abeLicenseInterface = xmlRpcAbeLicenseClient.get(None)
                    if abeLicenseInterface is not None:
                        stringBuffer.append(PROCESSING)
                        stringBuffer.append(unicode(abeLicenseInterface))
                    stringBuffer.append(END)
                    self.logUtil.putF(RESULT + unicode(stringBuffer), self, "test")
                    stringBuffer.delete(0, stringBuffer.length())
                except Exception as e:
                    list_.add(serverName)
                    self.logUtil.put("Test Error: " + unicode(stringBuffer), self, "test", e)
            self.logUtil.putF("Total Servers Failed: " + unicode(list_.size()) + " Failed Servers: " + unicode(list_), self, "test")
        except Exception as e:
            self.logUtil.put("Test Error: " + unicode(stringBuffer), self, "test", e)
    

    @staticmethod
    def main(args):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            licensingTest = LicenseClientAndServerTest(args)
            licensingTest.test()
        except Exception as e:
            logUtil = LogUtil.getInstance()
            logUtil.put(CommonStrings.getInstance().EXCEPTION, "main()", "main()", e)
# from java.io.File import File
# from java.io.FileReader import FileReader
# from java.io.LineNumberReader import LineNumberReader
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
# from org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.client.XmlRpcAbeLicenseRetrievalClient import XmlRpcAbeLicenseRetrievalClient
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.string.CommonStrings import CommonStrings


