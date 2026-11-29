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

from ab.java.lang.System import System
import traceback


class PrintLicenseInitInfo(object):
    PATH = "G:\\mnt\\bc\\mydev\\work\\allbinary_src\\licensing\\data\\"
    

    def __init__(self, options):
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        LicenseInitInfoUtil.getInstance().setFilePath(PrintLicenseInitInfo.PATH + PATH_GLOBALS.getInstance().INIT_PATH)
    

    # throws Exception
    def getLicenseInitInfo(self):
        from ab.org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.logic.io.file.FileFactory import FileFactory
        licenseInitInfoUtil = LicenseInitInfoUtil.getInstance()
        if FileFactory.getInstance().isFile(licenseInitInfoUtil.getFilePath()):
            return licenseInitInfoUtil.read()
        else:
            print("No Licence File at: " + unicode(licenseInitInfoUtil.getFilePath()))
            return LicenseInitInfo()
    

    def printInitInfo(self):
        from ab.org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            licenseInitInfo = self.getLicenseInitInfo()
            print("License ID: " + unicode(licenseInitInfo.getLicenseId()))
            list_ = licenseInitInfo.getServerList()
            size = list_.size()
            for index in range(0, size):
                print("Lic Serv: " + unicode(list_.get(index)))
        except Exception as e:
            print("Error: " + unicode(e), end="")
            traceback.print_exception(e)
    

    # throws Exception
    @staticmethod
    def main(args):
        initInfo = PrintLicenseInitInfo(args)
        initInfo.printInitInfo()
# from org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
# from org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
# from org.allbinary.logic.io.file.FileFactory import FileFactory
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.util.BasicArrayList import BasicArrayList


