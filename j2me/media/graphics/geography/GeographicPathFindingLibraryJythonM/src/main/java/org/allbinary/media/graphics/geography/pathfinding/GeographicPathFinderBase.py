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
# package org.allbinary.media.graphics.geography.pathfinding

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GeographicPathFinderBase(object):
    NULL_GEOGRAPHIC_PATH_FINDER_BASE = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        GeographicPathFinderBase._init_fields(self)
    

    # throws Exception
    def searchTotalPath(self, startPathFindingNodeList, endPathFindingNodeList, totalPaths):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    def searchTotalPathN(self, startPathFindingNodeList, endPathFindingNodeList, totalPaths, multipassState):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _GeographicPathFinderBase_NULL_GEOGRAPHIC_PATH_FINDER_BASE():
    return GeographicPathFinderBase()

lazy_static(GeographicPathFinderBase, "NULL_GEOGRAPHIC_PATH_FINDER_BASE", _GeographicPathFinderBase_NULL_GEOGRAPHIC_PATH_FINDER_BASE)

