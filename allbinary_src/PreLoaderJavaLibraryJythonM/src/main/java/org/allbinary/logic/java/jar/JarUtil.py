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
# package org.allbinary.logic.java.jar

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import traceback


class JarUtil(object):

    def _init_fields(self):
        if "jarURL" not in vars(self): self.jarURL = None
    

    @java_hints(jarURL="URL")
    def __init__(self, jarURL):
        from ab.java.net.URL import URL
        JarUtil._init_fields(self)
        self.jarURL = jarURL
    

    def show(self):
        from ab.java.util.jar.JarInputStream import JarInputStream
        cache = [0] * (1024)
        try:
            conn = self.jarURL.openConnection()
            jis = JarInputStream(conn.getInputStream())
            while True:
                entry = jis.getNextJarEntry()
                if entry is not None:
                    if not (java_predicate(entry, "isDirectory")):
                        offset = 0
                        i = 0
                        while ([i for i in (jis.read(cache, offset, (_jw if [_jw for _jw in (len(cache) - offset,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)),)][0]) != -1:
                            offset = (_jw if [_jw for _jw in (offset + i,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                            if offset >= len(cache):
                                newcache = [0] * (((((len(cache) + 1024) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                                __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(cache, 0, newcache, 0, len(cache))
                                cache = newcache
                        tmp = [0] * (offset)
                        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(cache, 0, tmp, 0, offset)
                        print((_js if [_js for _js in (entry.getName(),)][0] is not None else "null"))
                else:
                    break
        except OSError as ex:
            print(java_str(ex), file=__import__("sys").stderr)
            (lambda _jt: traceback.print_exception(type(_jt), _jt, None))(ex)
    

    # throws Exception
    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.java.net.URL import URL
        JarUtil(URL("file:///G:/mnt/bc/mydev/working/j2me/MiniSpaceWars/MiniSpaceWars/dist/MiniSpaceWars.jar")).show()
# from java.io.IOException import IOException
# from java.net.URL import URL
# from java.net.URLConnection import URLConnection
# from java.util.jar.JarEntry import JarEntry
# from java.util.jar.JarInputStream import JarInputStream


