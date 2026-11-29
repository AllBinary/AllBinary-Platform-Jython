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
# package org.allbinary.logic.io.file

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.System import System
import traceback
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileListFetcher(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
        self.subDirectory = SubDirectory.getInstance()

    def __init__(self):
        FileListFetcher._init_fields(self)
    

    @staticmethod
    def getInstance():
        return FileListFetcher.instance
    

    def getFiles_j1(self, path):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            files = self.subDirectory.search(AbFile.createAbFile(path))
            return files
        except Exception as e:
            traceback.print_exception(e)
            print("Error: " + unicode(e) + "\nMsg: " + unicode(e))
        return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getFiles_j2_1(self, path, includeExtensions):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.directory.DirectoryOrIncludeFileExtensionBooleanFileVisitor import DirectoryOrIncludeFileExtensionBooleanFileVisitor
        from ab.org.allbinary.logic.io.file.filter.VisitorFileFilter import VisitorFileFilter
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            includeExtensionBasicArrayList = BasicArrayListD()
            size = len(includeExtensions)
            for index in range(0, size):
                includeExtensionBasicArrayList.add(includeExtensions[index])
            visitorFileFilter = VisitorFileFilter(DirectoryOrIncludeFileExtensionBooleanFileVisitor(includeExtensionBasicArrayList))
            files = self.subDirectory.search(visitorFileFilter, AbFile.createAbFile(path))
            return files
        except Exception as e:
            traceback.print_exception(e)
            print("Error: " + unicode(e) + "\nMsg: " + unicode(e))
        return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getFiles_j2_2(self, path, includeExtension):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.directory.DirectoryOrIncludeFileExtensionBooleanFileVisitor import DirectoryOrIncludeFileExtensionBooleanFileVisitor
        from ab.org.allbinary.logic.io.file.filter.VisitorFileFilter import VisitorFileFilter
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            includeExtensionBasicArrayList = BasicArrayListD()
            includeExtensionBasicArrayList.add(includeExtension)
            visitorFileFilter = VisitorFileFilter(DirectoryOrIncludeFileExtensionBooleanFileVisitor(includeExtensionBasicArrayList))
            files = self.subDirectory.search(visitorFileFilter, AbFile.createAbFile(path))
            return files
        except Exception as e:
            traceback.print_exception(e)
            print("Error: " + unicode(e) + "\nMsg: " + unicode(e))
        return None
    

    def getFiles_j3(self, path, pathIncludes, includeExtension):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.directory.DirectoryOrIncludeFileExtensionBooleanFileVisitor import DirectoryOrIncludeFileExtensionBooleanFileVisitor
        from ab.org.allbinary.logic.io.file.filter.VisitorFileFilter import VisitorFileFilter
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            includeExtensionBasicArrayList = BasicArrayListD()
            includeExtensionBasicArrayList.add(includeExtension)
            visitorFileFilter = VisitorFileFilter(DirectoryOrIncludeFileExtensionBooleanFileVisitor(includeExtensionBasicArrayList, pathIncludes))
            files = self.subDirectory.search(visitorFileFilter, AbFile.createAbFile(path))
            return files
        except Exception as e:
            traceback.print_exception(e)
            print("Error: " + unicode(e) + "\nMsg: " + unicode(e))
        return None

    def getFiles(self, *args):
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or isinstance(args[1], list)):
            return FileListFetcher.__dict__["getFiles_j2_1"].__get__(self, FileListFetcher)(*args)
        if len(args) == 2:
            return FileListFetcher.__dict__["getFiles_j2_2"].__get__(self, FileListFetcher)(*args)
        implementation = FileListFetcher.__dict__.get("getFiles_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileListFetcher)(*args)
        return super(FileListFetcher, self).getFiles(*args)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getTrackedFiles_j2_1(self, path, includeExtensions):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.directory.DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor import DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor
        from ab.org.allbinary.logic.io.file.filter.VisitorFileFilter import VisitorFileFilter
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            includeExtensionBasicArrayList = BasicArrayListD()
            size = len(includeExtensions)
            for index in range(0, size):
                includeExtensionBasicArrayList.add(includeExtensions[index])
            visitorFileFilter = VisitorFileFilter(DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor(includeExtensionBasicArrayList))
            files = self.subDirectory.search(visitorFileFilter, AbFile.createAbFile(path))
            return files
        except Exception as e:
            traceback.print_exception(e)
            print("Error: " + unicode(e) + "\nMsg: " + unicode(e))
        return None
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getTrackedFiles_j2_2(self, path, includeExtension):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.directory.DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor import DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor
        from ab.org.allbinary.logic.io.file.filter.VisitorFileFilter import VisitorFileFilter
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            includeExtensionBasicArrayList = BasicArrayListD()
            includeExtensionBasicArrayList.add(includeExtension)
            visitorFileFilter = VisitorFileFilter(DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor(includeExtensionBasicArrayList))
            files = self.subDirectory.search(visitorFileFilter, AbFile.createAbFile(path))
            return files
        except Exception as e:
            traceback.print_exception(e)
            print("Error: " + unicode(e) + "\nMsg: " + unicode(e))
        return None

    def getTrackedFiles(self, *args):
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or isinstance(args[1], list)):
            return FileListFetcher.__dict__["getTrackedFiles_j2_1"].__get__(self, FileListFetcher)(*args)
        if len(args) == 2:
            return FileListFetcher.__dict__["getTrackedFiles_j2_2"].__get__(self, FileListFetcher)(*args)
        implementation = FileListFetcher.__dict__.get("getTrackedFiles_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileListFetcher)(*args)
        return super(FileListFetcher, self).getTrackedFiles(*args)
    

    def getDirectories(self, path):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.directory.DirectoryBooleanFileVisitor import DirectoryBooleanFileVisitor
        from ab.org.allbinary.logic.io.file.filter.VisitorFileFilter import VisitorFileFilter
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            visitorFileFilter = VisitorFileFilter(DirectoryBooleanFileVisitor())
            files = self.subDirectory.search(visitorFileFilter, AbFile.createAbFile(path))
            return files
        except Exception as e:
            traceback.print_exception(e)
            print("Error: " + unicode(e) + "\nMsg: " + unicode(e))
        return None
# from org.allbinary.logic.io.file.directory.DirectoryBooleanFileVisitor import DirectoryBooleanFileVisitor
# from org.allbinary.logic.io.file.directory.DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor import DirectoryOrIncludeFileExtensionAndTrackedBooleanFileVisitor
# from org.allbinary.logic.io.file.directory.DirectoryOrIncludeFileExtensionBooleanFileVisitor import DirectoryOrIncludeFileExtensionBooleanFileVisitor
# from org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
# from org.allbinary.logic.io.file.filter.VisitorFileFilter import VisitorFileFilter
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _FileListFetcher_instance():
    return FileListFetcher()

lazy_static(FileListFetcher, "instance", _FileListFetcher_instance)

