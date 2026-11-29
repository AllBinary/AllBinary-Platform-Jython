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
# package org.allbinary.logic.util.queue

from __future__ import absolute_import, division, print_function, unicode_literals

import threading


class BasicQueue(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.queueVector = BasicArrayListD()
    

    def __init__(self):
        BasicQueue._init_fields(self)
    

    # throws Exception
    def offer(self, anyType):
        with self._lock:
            return BasicQueue.__dict__["_offer_unlocked"].__get__(self, BasicQueue)(anyType)

    def _offer_unlocked(self, anyType):
        self.queueVector.add(anyType)
        return True
    

    def remove(self, anyType):
        with self._lock:
            return BasicQueue.__dict__["_remove_unlocked"].__get__(self, BasicQueue)(anyType)

    def _remove_unlocked(self, anyType):
        self.queueVector.remove(anyType)
    

    def removeLast(self):
        with self._lock:
            return BasicQueue.__dict__["_removeLast_unlocked"].__get__(self, BasicQueue)()

    def _removeLast_unlocked(self):
        anyType = self.queueVector.get(self.queueVector.size() - 1)
        self.queueVector.remove(anyType)
        return anyType
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


