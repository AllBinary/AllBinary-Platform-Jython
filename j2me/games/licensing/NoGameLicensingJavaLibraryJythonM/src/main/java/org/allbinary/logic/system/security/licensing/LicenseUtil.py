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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LicenseUtil(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()

    def __init__(self):
        LicenseUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return LicenseUtil.instance
    

    def init(self):
        pass
    

    def isRunning(self):
        with java_monitor(self.lockObject):
            return False
    

    @java_hints(running="bool")
    def setRunning(self, running):
        with java_monitor(self.lockObject):
            pass
    

    @java_hints(commandListener="CommandListener")
    def shouldWait(self, commandListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        return java_predicate(self, "isRunning")
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.thread.SynchObject import SynchObject


def _LicenseUtil_instance():
    return LicenseUtil()

lazy_static(LicenseUtil, "instance", _LicenseUtil_instance)

