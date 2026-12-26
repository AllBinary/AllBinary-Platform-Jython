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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TouchButtonFactory(object):
    SINGLETON = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.LIST = BasicArrayListUtil.getInstance().getImmutableInstance()
        self.list_ = self.LIST
        self.savedList = self.LIST
        self.saved = False
    

    @staticmethod
    def getInstance():
        return TouchButtonFactory.SINGLETON
    

    def __init__(self):
        TouchButtonFactory._init_fields(self)
    

    def defaultList(self):
        self.list_ = self.LIST
        self.toggle(False, self.LIST)
    

    @java_hints(save="bool", list_="BasicArrayList")
    def toggle(self, save, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        with java_monitor(self.lockObject):
            if list_ is not BasicArrayListUtil.getInstance().getImmutableInstance():
                self.savedList = list_
                if not (self.saved):
                    self.list_ = self.savedList
            else:
                if save:
                    if not (self.saved):
                        self.saved = True
                        self.savedList = self.list_
                        self.list_ = self.LIST
                    else:
                        pass
                else:
                    self.list_ = self.savedList
                    self.saved = False
    

    # throws Exception
    @java_hints(list_="BasicArrayList")
    def setList(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        if list_ is None:
            raise Exception("Null List")
        self.list_ = list_
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
# from org.allbinary.thread.SynchObject import SynchObject


def _TouchButtonFactory_SINGLETON():
    return TouchButtonFactory()

lazy_static(TouchButtonFactory, "SINGLETON", _TouchButtonFactory_SINGLETON)

