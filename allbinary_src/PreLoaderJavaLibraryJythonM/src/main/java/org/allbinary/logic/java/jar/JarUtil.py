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

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_predicate
import traceback


class JarUtil(object):

    def _init_fields(self):
        if "jarURL" not in vars(self): self.jarURL = None
    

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
                        while True:
                            i = jis.read(cache, offset, len(cache) - offset)
                            if not ((i) != -1): break
                            offset += i
                            if offset >= len(cache):
                                newcache = [0] * (len(cache) + 1024)
                                __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(cache, 0, newcache, 0, len(cache))
                                cache = newcache
                        tmp = [0] * (offset)
                        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(cache, 0, tmp, 0, offset)
                        print(entry.getName())
                else:
                    break
        except OSError as ex:
            print(ex)
            traceback.print_exception(ex)
    

    # throws Exception
    @staticmethod
    def main(args):
        from ab.java.net.URL import URL
        JarUtil(URL("file:///G:/mnt/bc/mydev/working/j2me/MiniSpaceWars/MiniSpaceWars/dist/MiniSpaceWars.jar")).show()
# from java.io.IOException import IOException
# from java.net.URL import URL
# from java.net.URLConnection import URLConnection
# from java.util.jar.JarEntry import JarEntry
# from java.util.jar.JarInputStream import JarInputStream


