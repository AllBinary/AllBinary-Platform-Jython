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
from ab.org.allbinary.logic.system.security.licensing.LockedUtilInterface import LockedUtilInterface


class LockedUtil(LockedUtilInterface):
    instance = None
    

    @staticmethod
    def getInstance():
        return LockedUtil.instance
    

    def isLocked(self):
        return False
    

    def isLockedFeature(self, lockableFeatrue):
        return False


def _LockedUtil_instance():
    return LockedUtil()

lazy_static(LockedUtil, "instance", _LockedUtil_instance)

