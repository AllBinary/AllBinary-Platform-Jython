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
# package org.allbinary.logic.io.file.directory

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static


class Directory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return Directory.instance
    

    def __init__(self):
        pass
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def create_j1_1(self, directoryAbPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return self.create(directoryAbPath.toFileSystemString())
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def remove_j1_1(self, existingDirectoryAbPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        self.remove(existingDirectoryAbPath.toFileSystemString())
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def create_j1_2(self, directory):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileFactory import FileFactory
        try:
            directoryFile = FileFactory.getInstance().getInstance(directory)
            if not (java_predicate(directoryFile, "isDirectory")):
                PreLogUtil.put("Creating Directories: " + directory, self, "create")
                if not (directoryFile.mkdirs()):
                    return False
            return True
        except Exception as e:
            PreLogUtil.putOE("Error Creating Directories: " + directory, self, "create", e)
            return False

    def create(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbPath" for base in type(args[0]).__mro__)):
            return Directory.__dict__["create_j1_1"].__get__(self, Directory)(*args)
        if len(args) == 1:
            return Directory.__dict__["create_j1_2"].__get__(self, Directory)(*args)
        implementation = Directory.__dict__.get("create_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Directory)(*args)
        return super(Directory, self).create(*args)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def remove_j1_2(self, existingDirectory):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileFactory import FileFactory
        existingDirectoryFile = FileFactory.getInstance().getInstance(existingDirectory)
        if java_predicate(existingDirectoryFile, "isDirectory"):
            if len(existingDirectoryFile.list_()) > 0:
                raise Exception("Did not remove category: " + existingDirectory + " because files exist")
            elif existingDirectoryFile.delete():
                PreLogUtil.put("Successfully Removed: " + existingDirectory, "Directory", "remove")
        else:
            raise Exception("Category Directory Is Missing:" + existingDirectory)

    def remove(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbPath" for base in type(args[0]).__mro__)):
            return Directory.__dict__["remove_j1_1"].__get__(self, Directory)(*args)
        if len(args) == 1:
            return Directory.__dict__["remove_j1_2"].__get__(self, Directory)(*args)
        implementation = Directory.__dict__.get("remove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Directory)(*args)
        return super(Directory, self).remove(*args)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def search_j2_1(self, fileFilter, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.search(fileFilter, file, False)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def search_j3_1(self, fileFilter, file, isRecursiveSearch):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        fileList = BasicArrayListD()
        recursiveFileList = None
        if java_predicate(file, "isDirectory"):
            fileArray = file.listFilesFileFilter(fileFilter)
            if fileArray is None:
                return fileList
            files = FileWrapperUtil.wrapFiles(fileArray)
            if files is None:
                return fileList
            size = len(files)
            for index in range(0, size):
                fileList.add(files[index])
                if isRecursiveSearch:
                    recursiveFileList = self.search(fileFilter, files[index], isRecursiveSearch)
                    fileList.addAllList(recursiveFileList)
        return fileList
    

    def search_j1(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.search(file, False)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def search_j2_2(self, file, isRecursiveSearch):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        fileList = BasicArrayListD()
        recursiveFileList = None
        if java_predicate(file, "isDirectory"):
            fileArray = file.listFiles()
            if fileArray is None:
                return fileList
            files = FileWrapperUtil.wrapFiles(fileArray)
            if files is None:
                return fileList
            for index in range(0, len(files)):
                fileList.add(files[index])
                if isRecursiveSearch:
                    recursiveFileList = self.search(files[index], isRecursiveSearch)
                    fileList.addAllList(recursiveFileList)
        return fileList
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def search_j2_3(self, searchValue, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.search(searchValue, file, False)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def search_j3_2(self, searchValue, file, isRecursiveSearch):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        fileList = BasicArrayListD()
        recursiveFileList = None
        if java_predicate(file, "isDirectory"):
            fileArray = file.listFiles()
            if fileArray is None:
                return fileList
            files = FileWrapperUtil.wrapFiles(fileArray)
            if files is None:
                return fileList
            for index in range(0, len(files)):
                if files[index].getPath().indexOf(searchValue) >= 0:
                    fileList.add(files[index])
                if isRecursiveSearch:
                    recursiveFileList = self.search(searchValue, files[index], isRecursiveSearch)
                    fileList.addAllList(recursiveFileList)
        return fileList
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def search_j2_4(self, level, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.search(level, file, False)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def search_j3_3(self, level, file, isRecursiveSearch):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        fileList = BasicArrayListD()
        recursiveFileList = None
        if java_predicate(file, "isDirectory"):
            fileArray = file.listFiles()
            if fileArray is None:
                return fileList
            files = FileWrapperUtil.wrapFiles(fileArray)
            if files is None:
                return fileList
            for index in range(0, len(files)):
                fileList.add(files[index])
                if level <= 0:
                    return fileList
                recursiveFileList = self.search(level - 1, files[index], isRecursiveSearch)
                fileList.addAllList(recursiveFileList)
        return fileList

    def search(self, *args):
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "FileFilter" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbFile" for base in type(args[1]).__mro__)):
            return Directory.__dict__["search_j2_1"].__get__(self, Directory)(*args)
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "FileFilter" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbFile" for base in type(args[1]).__mro__)) and isinstance(args[2], bool):
            return Directory.__dict__["search_j3_1"].__get__(self, Directory)(*args)
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "AbFile" for base in type(args[0]).__mro__)) and isinstance(args[1], bool):
            return Directory.__dict__["search_j2_2"].__get__(self, Directory)(*args)
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or any(base.__name__ == "AbFile" for base in type(args[1]).__mro__)):
            return Directory.__dict__["search_j2_3"].__get__(self, Directory)(*args)
        if len(args) == 3 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or any(base.__name__ == "AbFile" for base in type(args[1]).__mro__)) and isinstance(args[2], bool):
            return Directory.__dict__["search_j3_2"].__get__(self, Directory)(*args)
        if len(args) == 2:
            return Directory.__dict__["search_j2_4"].__get__(self, Directory)(*args)
        if len(args) == 3:
            return Directory.__dict__["search_j3_3"].__get__(self, Directory)(*args)
        implementation = Directory.__dict__.get("search_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Directory)(*args)
        return super(Directory, self).search(*args)
# from java.io.FileFilter import FileFilter
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileFactory import FileFactory
# from org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _Directory_instance():
    return Directory()

lazy_static(Directory, "instance", _Directory_instance)

