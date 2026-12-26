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
# package org.allbinary.business.init.db

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo


#import org.allbinary.logic.communication.log.config.type.LogConfigTypes;
@java_inherited_overloads
class DbInitInfo(DbConnectionInfo):
    _lock = threading.RLock()
    

    @java_hints(initFileName="str", read="bool")
    def __init__(self, initFileName, read):
        super(DbInitInfo, self).__init__()
    

    def getUrl(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        url = java_super_call(super(DbInitInfo, self), "getUrl")
        PreLogUtil.put("Url: " + (url if url is not None else "null"), self, "getUrl")
        return url
    

    # throws Exception
    def write(self):
        with self._lock:
            return DbInitInfo.__dict__["_write_unlocked"].__get__(self, DbInitInfo)()

    def _write_unlocked(self):
        pass
    

    # throws Exception
    def load(self):
        with self._lock:
            return DbInitInfo.__dict__["_load_unlocked"].__get__(self, DbInitInfo)()

    def _load_unlocked(self):
        pass
    

    @java_hints(value="bool")
    def setHasRead(self, value):
        with self._lock:
            return DbInitInfo.__dict__["_setHasRead_unlocked"].__get__(self, DbInitInfo)(value)

    @java_hints(value="bool")
    def _setHasRead_unlocked(self, value):
        pass
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil


