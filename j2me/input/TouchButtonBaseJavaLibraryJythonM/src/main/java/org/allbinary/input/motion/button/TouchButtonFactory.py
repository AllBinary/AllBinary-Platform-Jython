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

import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TouchButtonFactory(object):
    SINGLETON = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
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
    

    def toggle(self, save, list_):
        with self._lock:
            return TouchButtonFactory.__dict__["_toggle_unlocked"].__get__(self, TouchButtonFactory)(save, list_)

    def _toggle_unlocked(self, save, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        if list_ != BasicArrayListUtil.getInstance().getImmutableInstance():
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


def _TouchButtonFactory_SINGLETON():
    return TouchButtonFactory()

lazy_static(TouchButtonFactory, "SINGLETON", _TouchButtonFactory_SINGLETON)

