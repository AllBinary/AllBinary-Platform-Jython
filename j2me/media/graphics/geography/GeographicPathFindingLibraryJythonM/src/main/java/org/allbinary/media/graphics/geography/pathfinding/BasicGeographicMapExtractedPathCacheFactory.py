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
class BasicGeographicMapExtractedPathCacheFactory(BaseBasicArrayListCache):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("maxConcurrentPaths", 0)
        vars(self).setdefault("maxPaths", 0)

    def _init_fields(self):
        if "maxConcurrentPaths" not in vars(self): self.maxConcurrentPaths = 0
        if "maxPaths" not in vars(self): self.maxPaths = 0
    

    @staticmethod
    def getInstance():
        return BasicGeographicMapExtractedPathCacheFactory.instance
    

    def __init__(self):
        BasicGeographicMapExtractedPathCacheFactory._java_defaults(self)
        super(BasicGeographicMapExtractedPathCacheFactory, self).__init__()
        BasicGeographicMapExtractedPathCacheFactory._init_fields(self)
    

    @java_hints(maxConcurrentPaths="int", maxPaths="int")
    def init(self, maxConcurrentPaths, maxPaths):
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        if maxConcurrentPaths != self.maxConcurrentPaths:
            for index in range(maxConcurrentPaths, self.maxConcurrentPaths - 1, -1):
                self.list_.add(BasicArrayListS(maxPaths))
            self.maxConcurrentPaths = maxConcurrentPaths
        self.maxPaths = maxPaths
    

    def getPath(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        if self.list_.size() > 0:
            return self.list_.removeAt(0)
        else:
            return BasicArrayListS(self.maxPaths)
    

    @java_hints(list_="BasicArrayList")
    def release(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_.clear()
        self.list_.add(list_)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListS import BasicArrayListS


def _BasicGeographicMapExtractedPathCacheFactory_instance():
    return BasicGeographicMapExtractedPathCacheFactory()

lazy_static(BasicGeographicMapExtractedPathCacheFactory, "instance", _BasicGeographicMapExtractedPathCacheFactory_instance)

