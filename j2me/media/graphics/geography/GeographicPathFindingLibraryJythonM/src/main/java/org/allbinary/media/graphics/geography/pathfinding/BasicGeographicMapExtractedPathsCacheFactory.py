# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.graphics.geography.pathfinding

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.cache.BaseBasicArrayListCache import BaseBasicArrayListCache


@java_inherited_overloads
class BasicGeographicMapExtractedPathsCacheFactory(BaseBasicArrayListCache):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("maxConcurrentPaths", 0)
        vars(self).setdefault("maxPaths", 0)

    def _init_fields(self):
        if "maxConcurrentPaths" not in vars(self): self.maxConcurrentPaths = 0
        if "maxPaths" not in vars(self): self.maxPaths = 0
    

    @staticmethod
    def getInstance():
        return BasicGeographicMapExtractedPathsCacheFactory.instance
    

    def __init__(self):
        BasicGeographicMapExtractedPathsCacheFactory._java_defaults(self)
        super(BasicGeographicMapExtractedPathsCacheFactory, self).__init__()
        BasicGeographicMapExtractedPathsCacheFactory._init_fields(self)
    

    @java_hints(maxConcurrentPaths="int", maxPaths="int")
    def init(self, maxConcurrentPaths, maxPaths):
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        if maxConcurrentPaths != self.maxConcurrentPaths:
            for index in range(maxConcurrentPaths, self.maxConcurrentPaths - 1, -1):
                self.list_.add(BasicArrayListS(maxPaths))
            self.maxConcurrentPaths = maxConcurrentPaths
        self.maxPaths = maxPaths
    

    def getPaths(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        if self.list_.size() > 0:
            return self.list_.removeAt(0)
        else:
            return BasicArrayListS(self.maxPaths)
    

    @java_hints(list_="BasicArrayList")
    def release(self, list_):
        from ab.org.allbinary.media.graphics.geography.pathfinding.BasicGeographicMapExtractedPathCacheFactory import BasicGeographicMapExtractedPathCacheFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            BasicGeographicMapExtractedPathCacheFactory.getInstance().release(list_.get(index))
        list_.clear()
        self.list_.add(list_)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListS import BasicArrayListS


def _BasicGeographicMapExtractedPathsCacheFactory_instance():
    return BasicGeographicMapExtractedPathsCacheFactory()

lazy_static(BasicGeographicMapExtractedPathsCacheFactory, "instance", _BasicGeographicMapExtractedPathsCacheFactory_instance)

