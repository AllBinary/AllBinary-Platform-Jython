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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class LicenseStrings(object):
    instance = None

    def _init_fields(self):
        self.LOCKED = "Demo Locked Feature"

    def __init__(self):
        LicenseStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return LicenseStrings.instance


def _LicenseStrings_instance():
    return LicenseStrings()

lazy_static(LicenseStrings, "instance", _LicenseStrings_instance)

