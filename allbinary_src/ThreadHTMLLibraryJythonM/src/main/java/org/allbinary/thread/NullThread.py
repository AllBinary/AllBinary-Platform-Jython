# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.thread

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaThread import JavaThread
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class NullThread(object):
    NULL_THREAD = None
# from org.allbinary.logic.string.StringUtil import StringUtil


def _NullThread_NULL_THREAD():
    from ab.org.allbinary.thread.NullRunnable import NullRunnable
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return JavaThread(target=NullRunnable.getInstance().run, name=StringUtil.getInstance().EMPTY_STRING)

lazy_static(NullThread, "NULL_THREAD", _NullThread_NULL_THREAD)

