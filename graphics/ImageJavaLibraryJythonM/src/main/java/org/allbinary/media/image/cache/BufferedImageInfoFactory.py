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
# package org.allbinary.media.image.cache

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BufferedImageInfoFactory(object):
    hashMap = None
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance(width, height, type_):
        from ab.org.allbinary.media.image.cache.BufferedImageInfo import BufferedImageInfo
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringbuffer = StringMaker()
        stringbuffer.appendint(width)
        stringbuffer.appendint(height)
        stringbuffer.appendint(type_)
        key = unicode(stringbuffer)
        bufferedImageInfo = BufferedImageInfoFactory.hashMap.get(key)
        if bufferedImageInfo is None:
            bufferedImageInfo = BufferedImageInfo(width, height, type_)
            BufferedImageInfoFactory.hashMap.put(key, bufferedImageInfo)
        return bufferedImageInfo
# from java.util.HashMap import HashMap
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


def _BufferedImageInfoFactory_hashMap():
    from ab.java.util.HashMap import HashMap
    from ab.org.allbinary.logic.StdUtil import StdUtil
    return StdUtil.getInstance().createHashMap()

lazy_static(BufferedImageInfoFactory, "hashMap", _BufferedImageInfoFactory_hashMap)

