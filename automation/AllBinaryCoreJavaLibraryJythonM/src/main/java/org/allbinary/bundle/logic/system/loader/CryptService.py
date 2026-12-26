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
# package org.allbinary.bundle.logic.system.loader

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class CryptService(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.AbCryptUtil import AbCryptUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.abCryptUtil = AbCryptUtil.getInstance()
    

    def __init__(self):
        from ab.org.allbinary.globals.Globals import Globals
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        CryptService._init_fields(self)
        Globals.getInstance().init(__import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.getSystemClassLoader(), "./")
        self.logUtil.putF("Set Globals: " + (_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", name="str", inputStream="InputStream")
    def getDecryptedInputStream(self, abeClientInformation, name, inputStream):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.system.security.AbKeys import AbKeys
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        try:
            key = AbKeys.getInstance().getKey(abeClientInformation, name)
            decrypted = self.abCryptUtil.decrypt(inputStream, key)
            return ByteArrayInputStream(decrypted)
        except LicensingException as e:
            self.showLicenseDialog(abeClientInformation, e)
        except Exception as e:
            self.showLicenseDialog(abeClientInformation, e)
        return None
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", e="Exception")
    def showLicenseDialog(self, abeClientInformation, e):
        from ab.org.allbinary.gui.dialog.BasicTextJDialog import BasicTextJDialog
        from ab.org.allbinary.gui.dialog.ExitCloseListener import ExitCloseListener
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.AbeLicenseInterface import AbeLicenseInterface
        from ab.org.allbinary.logic.system.security.licensing.AbeLicenseInterfaceFactory import AbeLicenseInterfaceFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeNoLicense import AbeNoLicense
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        try:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
            basicTextJDialog = BasicTextJDialog(unicode(e))
            try:
                abeLicenseInterface = AbeLicenseInterfaceFactory.getInstance().getLicenseInstance(abeClientInformation)
                if abeLicenseInterface is not AbeNoLicense.getInstance():
                    if java_predicate(abeLicenseInterface, "isValid"):
                        basicTextJDialog.setText("Subscription Invalid")
            except LicensingException as e2:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e2)
            basicTextJDialog.addCloseListener(ExitCloseListener())
            basicTextJDialog.setVisible(True)
        except Exception as e3:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e3)
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.InputStream import InputStream
# from org.allbinary.globals.Globals import Globals
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.gui.dialog.BasicTextJDialog import BasicTextJDialog
# from org.allbinary.gui.dialog.ExitCloseListener import ExitCloseListener
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.AbCryptUtil import AbCryptUtil
# from org.allbinary.logic.system.security.AbKeys import AbKeys
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.AbeLicenseInterface import AbeLicenseInterface
# from org.allbinary.logic.system.security.licensing.AbeLicenseInterfaceFactory import AbeLicenseInterfaceFactory
# from org.allbinary.logic.system.security.licensing.AbeNoLicense import AbeNoLicense
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.string.CommonStrings import CommonStrings


