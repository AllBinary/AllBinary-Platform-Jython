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
# package org.allbinary.logic.system.loader

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.system.loader.NativeLibraryHelperWrapper import NativeLibraryHelperWrapper


@java_inherited_overloads
class SecuredNativeLibraryHelperWrapper(NativeLibraryHelperWrapper):
    def _java_defaults(self):
        vars(self).setdefault("securedNativeLibraryInterface", None)

    def _init_fields(self):
        if "securedNativeLibraryInterface" not in vars(self): self.securedNativeLibraryInterface = None
    

    def __init__(self, securedNativeLibraryInterface):
        SecuredNativeLibraryHelperWrapper._java_defaults(self)
        super(SecuredNativeLibraryHelperWrapper, self).__init__(securedNativeLibraryInterface.getLibraryName())
        SecuredNativeLibraryHelperWrapper._init_fields(self)
        self.securedNativeLibraryInterface = securedNativeLibraryInterface
    

    # throws LicensingException
    def unlock(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.AbKeys import AbKeys
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        return self.securedNativeLibraryInterface.unlock(AbKeys.getInstance().getKey(abeClientInformation, self.securedNativeLibraryInterface.getName()))
# from org.allbinary.logic.system.security.AbKeys import AbKeys
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException


