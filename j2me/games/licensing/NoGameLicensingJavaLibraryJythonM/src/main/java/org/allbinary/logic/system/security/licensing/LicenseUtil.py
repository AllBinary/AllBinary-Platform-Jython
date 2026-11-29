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

from ab.java.lang.JavaRuntimeStatic import java_predicate
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LicenseUtil(object):
    instance = None
    _lock = threading.RLock()
    

    @staticmethod
    def getInstance():
        return LicenseUtil.instance
    

    def init(self):
        pass
    

    def isRunning(self):
        with self._lock:
            return LicenseUtil.__dict__["_isRunning_unlocked"].__get__(self, LicenseUtil)()

    def _isRunning_unlocked(self):
        return False
    

    def setRunning(self, running):
        with self._lock:
            return LicenseUtil.__dict__["_setRunning_unlocked"].__get__(self, LicenseUtil)(running)

    def _setRunning_unlocked(self, running):
        pass
    

    def shouldWait(self, commandListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        return java_predicate(self, "isRunning")
# from javax.microedition.lcdui.CommandListener import CommandListener


def _LicenseUtil_instance():
    return LicenseUtil()

lazy_static(LicenseUtil, "instance", _LicenseUtil_instance)

