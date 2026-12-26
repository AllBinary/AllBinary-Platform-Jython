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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import traceback


class PrintLicenseInitInfo(object):
    PATH = "G:\\mnt\\bc\\mydev\\work\\allbinary_src\\licensing\\data\\"
    

    @java_hints(options="list[str]")
    def __init__(self, options):
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        LicenseInitInfoUtil.getInstance().setFilePath((PrintLicenseInitInfo.PATH if PrintLicenseInitInfo.PATH is not None else "null") + (_js if [_js for _js in (PATH_GLOBALS.getInstance().INIT_PATH,)][0] is not None else "null"))
    

    # throws Exception
    def getLicenseInitInfo(self):
        from ab.org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.logic.io.file.FileFactory import FileFactory
        licenseInitInfoUtil = LicenseInitInfoUtil.getInstance()
        if FileFactory.getInstance().isFile(licenseInitInfoUtil.getFilePath()):
            return licenseInitInfoUtil.read()
        else:
            print("No Licence File at: " + (_js if [_js for _js in (licenseInitInfoUtil.getFilePath(),)][0] is not None else "null"))
            return LicenseInitInfo()
    

    def printInitInfo(self):
        from ab.org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            licenseInitInfo = self.getLicenseInitInfo()
            print("License ID: " + (_js if [_js for _js in (licenseInitInfo.getLicenseId(),)][0] is not None else "null"))
            list_ = licenseInitInfo.getServerList()
            size = list_.size()
            for index in range(0, size):
                print("Lic Serv: " + java_str(list_.get(index)))
        except Exception as e:
            print("Error: " + java_str(e), end="")
            (lambda _jt: traceback.print_exception(type(_jt), _jt, None))(e)
    

    # throws Exception
    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        initInfo = PrintLicenseInitInfo(args)
        initInfo.printInitInfo()
# from org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
# from org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
# from org.allbinary.logic.io.file.FileFactory import FileFactory
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.util.BasicArrayList import BasicArrayList


